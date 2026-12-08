from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.shortcuts import get_object_or_404
from django.utils import timezone
from courses.models import Course, Lesson
from progress.models import Enrollment, LessonProgress
from labs.models import Lab, LabTask, LabProgress


class EnrollCourseAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, course_id):
        course = get_object_or_404(Course, id=course_id, is_published=True)
        enrollment, created = Enrollment.objects.get_or_create(user=request.user, course=course)
        return Response({
            'success': True,
            'created': created,
            'course_id': course.id,
            'course_title': course.title,
            'progress': float(enrollment.progress)
        }, status=status.HTTP_200_OK)


class MarkLessonCompleteAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, lesson_id):
        lesson = get_object_or_404(Lesson, id=lesson_id)
        course = lesson.course

        # Server-side authorization check: must be enrolled or staff/admin
        is_staff_or_admin = request.user.is_staff or getattr(request.user, 'role', '') == 'admin'

        if not lesson.is_published and not is_staff_or_admin:
            return Response({'error': 'This lesson is unpublished.'}, status=status.HTTP_404_NOT_FOUND)

        enrollment = Enrollment.objects.filter(user=request.user, course=course).first()
        if not enrollment and not is_staff_or_admin:
            return Response({'error': 'Active course enrollment required.'}, status=status.HTTP_403_FORBIDDEN)

        if not enrollment:
            enrollment, _ = Enrollment.objects.get_or_create(user=request.user, course=course)

        lesson_progress, _ = LessonProgress.objects.get_or_create(
            user=request.user,
            lesson=lesson,
            defaults={'course': course}
        )
        
        # Toggle or mark complete
        action = request.data.get('action')
        if action == 'toggle':
            lesson_progress.completed = not lesson_progress.completed
        else:
            lesson_progress.completed = True

        if lesson_progress.completed:
            lesson_progress.completed_at = timezone.now()
            try:
                from progress.activity_service import log_learning_event
                from progress.models import Notification
                log_learning_event(
                    user=request.user,
                    event_type=Notification.TYPE_LESSON_COMPLETED,
                    title=f"Lesson Completed: {lesson.title}",
                    message=f"You completed '{lesson.title}' in {course.title}.",
                    target_url=f"/courses/{course.slug}/lessons/{lesson.id}/"
                )
            except Exception:
                pass
        else:
            lesson_progress.completed_at = None
        lesson_progress.save()

        # Recalculate enrollment progress
        new_progress = enrollment.recalculate_progress()

        return Response({
            'success': True,
            'lesson_id': lesson.id,
            'completed': lesson_progress.completed,
            'course_progress': float(new_progress)
        }, status=status.HTTP_200_OK)


class ToggleBookmarkAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, lesson_id):
        lesson = get_object_or_404(Lesson, id=lesson_id)
        course = lesson.course

        is_staff_or_admin = request.user.is_staff or getattr(request.user, 'role', '') == 'admin'
        if not Enrollment.objects.filter(user=request.user, course=course).exists() and not is_staff_or_admin:
            return Response({'error': 'Active course enrollment required.'}, status=status.HTTP_403_FORBIDDEN)

        lesson_progress, _ = LessonProgress.objects.get_or_create(
            user=request.user,
            lesson=lesson,
            defaults={'course': course}
        )
        lesson_progress.is_bookmarked = not lesson_progress.is_bookmarked
        lesson_progress.save()

        return Response({
            'success': True,
            'lesson_id': lesson.id,
            'is_bookmarked': lesson_progress.is_bookmarked
        }, status=status.HTTP_200_OK)


class SaveLessonNotesAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, lesson_id):
        lesson = get_object_or_404(Lesson, id=lesson_id)
        course = lesson.course

        is_staff_or_admin = request.user.is_staff or getattr(request.user, 'role', '') == 'admin'
        if not Enrollment.objects.filter(user=request.user, course=course).exists() and not is_staff_or_admin:
            return Response({'error': 'Active course enrollment required.'}, status=status.HTTP_403_FORBIDDEN)

        notes_text = request.data.get('notes', '')

        lesson_progress, _ = LessonProgress.objects.get_or_create(
            user=request.user,
            lesson=lesson,
            defaults={'course': course}
        )
        lesson_progress.notes = notes_text
        lesson_progress.save()

        return Response({
            'success': True,
            'lesson_id': lesson.id,
            'notes': lesson_progress.notes,
            'message': 'Notes saved.'
        }, status=status.HTTP_200_OK)


class CompleteLabAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, slug):
        lab = get_object_or_404(Lab, slug=slug, is_published=True)
        progress, created = LabProgress.objects.get_or_create(user=request.user, lab=lab)
        progress.completed = True
        progress.score = lab.points
        progress.attempts += 1
        progress.completed_at = timezone.now()
        progress.completed_tasks = list(lab.tasks.values_list('id', flat=True))
        progress.save()

        try:
            from progress.activity_service import log_learning_event
            from progress.models import Notification
            log_learning_event(
                user=request.user,
                event_type=Notification.TYPE_LAB_COMPLETED,
                title=f"Lab Solved: {lab.title}",
                message=f"You successfully completed practical lab '{lab.title}' earning {progress.score} points.",
                target_url=f"/labs/{lab.slug}/"
            )
        except Exception:
            pass

        return Response({
            'success': True,
            'lab_slug': lab.slug,
            'completed': True,
            'score': progress.score
        }, status=status.HTTP_200_OK)


class SubmitLabTaskAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, slug):
        lab = get_object_or_404(Lab, slug=slug, is_published=True)
        task_id = request.data.get('task_id')
        answer = str(request.data.get('answer', '')).strip()

        task = get_object_or_404(LabTask, id=task_id, lab=lab)

        progress, _ = LabProgress.objects.get_or_create(
            user=request.user,
            lab=lab,
            defaults={'attempts': 1, 'score': 0, 'completed_tasks': [], 'revealed_hints': [], 'history': []}
        )

        completed_tasks = list(progress.completed_tasks or [])
        
        # Check answer (case-insensitive flag / answer matching)
        expected = task.expected_answer.strip()
        is_correct = (answer.lower() == expected.lower())

        if not is_correct:
            return Response({
                'success': True,
                'correct': False,
                'task_id': task.id,
                'message': 'Incorrect flag or answer. Review the exercise simulation output or check the hint.'
            }, status=status.HTTP_200_OK)

        # Mark task as completed if not already completed
        if task.id not in completed_tasks:
            completed_tasks.append(task.id)
            progress.completed_tasks = completed_tasks

        # Recalculate score based on completed tasks
        all_tasks = list(lab.tasks.all())
        earned_score = sum(t.points for t in all_tasks if t.id in completed_tasks)
        progress.score = min(earned_score, lab.points)

        # Check if all tasks completed
        all_task_ids = set(t.id for t in all_tasks)
        all_completed = all_task_ids.issubset(set(completed_tasks))
        if all_completed and not progress.completed:
            progress.completed = True
            progress.completed_at = timezone.now()
            try:
                from progress.activity_service import log_learning_event
                from progress.models import Notification
                log_learning_event(
                    user=request.user,
                    event_type=Notification.TYPE_LAB_COMPLETED,
                    title=f"Lab Solved: {lab.title}",
                    message=f"You successfully completed practical lab '{lab.title}' earning {progress.score} points.",
                    target_url=f"/labs/{lab.slug}/"
                )
            except Exception:
                pass

        progress.save()

        return Response({
            'success': True,
            'correct': True,
            'task_id': task.id,
            'task_number': task.task_number,
            'task_title': task.title,
            'score': progress.score,
            'total_points': lab.points,
            'completed_tasks_count': len(completed_tasks),
            'total_tasks_count': len(all_tasks),
            'lab_completed': progress.completed,
            'message': f"Correct! Task {task.task_number} solved (+{task.points} pts)."
        }, status=status.HTTP_200_OK)


class RevealLabHintAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, slug):
        lab = get_object_or_404(Lab, slug=slug, is_published=True)
        task_id = request.data.get('task_id')
        task = get_object_or_404(LabTask, id=task_id, lab=lab)

        progress, _ = LabProgress.objects.get_or_create(
            user=request.user,
            lab=lab,
            defaults={'attempts': 1, 'score': 0, 'completed_tasks': [], 'revealed_hints': [], 'history': []}
        )

        revealed = list(progress.revealed_hints or [])
        if task.id not in revealed:
            revealed.append(task.id)
            progress.revealed_hints = revealed
            progress.save()

        return Response({
            'success': True,
            'task_id': task.id,
            'hint': task.hint or "Review the lab instructions and scenario."
        }, status=status.HTTP_200_OK)
