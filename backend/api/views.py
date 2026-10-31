from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status, permissions
from django.shortcuts import get_object_or_404
from django.utils import timezone
from courses.models import Course, Lesson
from progress.models import Enrollment, LessonProgress
from labs.models import Lab, LabProgress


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

        # Ensure user is enrolled
        enrollment, _ = Enrollment.objects.get_or_create(user=request.user, course=course)

        lesson_progress, _ = LessonProgress.objects.get_or_create(
            user=request.user,
            lesson=lesson,
            defaults={'course': course}
        )
        lesson_progress.completed = True
        lesson_progress.completed_at = timezone.now()
        lesson_progress.save()

        # Recalculate enrollment progress
        new_progress = enrollment.recalculate_progress()

        return Response({
            'success': True,
            'lesson_id': lesson.id,
            'completed': True,
            'course_progress': float(new_progress)
        }, status=status.HTTP_200_OK)


class CompleteLabAPIView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def post(self, request, slug):
        lab = get_object_or_404(Lab, slug=slug, is_published=True)
        progress, created = LabProgress.objects.get_or_create(user=request.user, lab=lab)
        progress.completed = True
        progress.score = 100
        progress.attempts += 1
        progress.completed_at = timezone.now()
        progress.save()

        return Response({
            'success': True,
            'lab_slug': lab.slug,
            'completed': True,
            'score': progress.score
        }, status=status.HTTP_200_OK)
