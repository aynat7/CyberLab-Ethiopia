from datetime import timedelta
import json
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.db.models import Avg, Sum, Count
from django.http import JsonResponse
from django.utils import timezone

from courses.models import Course, Lesson, Module, Category
from quizzes.models import Quiz, QuizAttempt
from labs.models import Lab, LabProgress
from progress.models import (
    Enrollment, LessonProgress, Achievement, UserAchievement, Feedback,
    Notification, StudentActivity
)

User = get_user_model()


def home_view(request):
    featured_courses = (
        Course.objects.filter(is_published=True)
        .select_related('category')
        .annotate(
            module_count=Count('modules', distinct=True),
            lesson_count=Count('lessons', distinct=True),
        )
        .order_by('sort_order', '-created_at')[:3]
    )
    total_courses = Course.objects.filter(is_published=True).count()
    total_students = User.objects.filter(role=User.ROLE_STUDENT).count()
    total_labs = Lab.objects.filter(is_published=True).count()
    total_lessons = Lesson.objects.filter(is_published=True).count()
    recent_labs = Lab.objects.filter(is_published=True).prefetch_related('tasks').order_by('sort_order')[:4]
    enrolled_course_ids = []
    if request.user.is_authenticated:
        enrolled_course_ids = list(
            Enrollment.objects.filter(user=request.user).values_list('course_id', flat=True)
        )

    return render(request, 'pages/home.html', {
        'featured_courses': featured_courses,
        'total_courses': total_courses,
        'total_students': total_students,
        'total_labs': total_labs,
        'total_lessons': total_lessons,
        'recent_labs': recent_labs,
        'enrolled_course_ids': enrolled_course_ids,
    })


def about_view(request):
    return render(request, 'pages/about.html')


def faq_view(request):
    """
    Dedicated FAQ & Knowledge Base for CyberLab Ethiopia.
    """
    return render(request, 'pages/faq.html')


def learning_paths_view(request):
    """
    Structured cybersecurity learning paths & career roadmap.
    """
    courses = Course.objects.filter(is_published=True).select_related('category')
    total_labs = Lab.objects.filter(is_published=True).count()
    return render(request, 'pages/learning_paths.html', {
        'courses': courses,
        'total_labs': total_labs,
    })


def contact_view(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()

        if name and email and subject and message:
            Feedback.objects.create(
                user=request.user if request.user.is_authenticated else None,
                name=name,
                email=email,
                subject=subject,
                message=message,
            )
            messages.success(request, 'Thank you! Your feedback has been submitted successfully.')
            return redirect('contact')
        else:
            messages.error(request, 'Please complete all required fields.')

    return render(request, 'pages/contact.html')


@login_required
def student_dashboard_view(request):
    # Allow platform admins to view the student dashboard if '?as_student=1' is set
    if request.user.is_platform_admin and request.GET.get('as_student') != '1':
        return redirect('admin_dashboard')

    user = request.user
    now = timezone.now()

    # 1. Personalized Greeting
    current_hour = now.hour
    if current_hour < 12:
        greeting = "Good morning"
    elif current_hour < 17:
        greeting = "Good afternoon"
    else:
        greeting = "Good evening"

    # 2. Student Enrollments & Course Progress Calculation
    enrollments_qs = Enrollment.objects.filter(user=user).select_related('course', 'course__category').order_by('-last_accessed')

    enrolled_courses_data = []
    total_lessons_in_enrolled = 0
    completed_courses_count = 0
    next_up_lesson = None
    next_up_course = None
    enrolled_course_ids = []

    for enr in enrollments_qs:
        course = enr.course
        enrolled_course_ids.append(course.id)

        # Recalculate progress for up-to-date accuracy
        progress_val = enr.recalculate_progress()
        if progress_val >= 100:
            completed_courses_count += 1

        course_lessons = list(course.lessons.order_by('module__sort_order', 'sort_order'))
        total_course_lessons = len(course_lessons)
        total_lessons_in_enrolled += total_course_lessons

        completed_in_course = set(
            LessonProgress.objects.filter(user=user, course=course, completed=True)
            .values_list('lesson_id', flat=True)
        )

        # First unfinished lesson in this course
        next_lesson_in_course = None
        for l in course_lessons:
            if l.id not in completed_in_course:
                next_lesson_in_course = l
                break

        # Global next up lesson (first encountered in most recently accessed courses)
        if not next_up_lesson and next_lesson_in_course:
            next_up_lesson = next_lesson_in_course
            next_up_course = course

        enrolled_courses_data.append({
            'enrollment': enr,
            'course': course,
            'progress': float(progress_val),
            'total_lessons': total_course_lessons,
            'completed_lessons': len(completed_in_course),
            'next_lesson': next_lesson_in_course,
            'is_completed': progress_val >= 100,
        })

    # 3. Learning Statistics
    enrolled_courses_count = len(enrolled_courses_data)
    completed_lessons_count = LessonProgress.objects.filter(user=user, completed=True).count()
    completed_labs_count = LabProgress.objects.filter(user=user, completed=True).count()

    # Total learning hours from completed lessons + completed labs (est. 20 min/lab)
    lesson_minutes = LessonProgress.objects.filter(user=user, completed=True).aggregate(
        total_min=Sum('lesson__duration_mins')
    )['total_min'] or 0
    total_minutes = lesson_minutes + (completed_labs_count * 20)
    learning_hours = round(total_minutes / 60.0, 1)

    # Quiz average score
    quiz_stats = QuizAttempt.objects.filter(user=user).aggregate(
        avg_score=Avg('score'),
        total_quizzes=Count('id')
    )
    quiz_avg_score = round(float(quiz_stats['avg_score']), 1) if quiz_stats['avg_score'] is not None else 0
    total_quiz_attempts = quiz_stats['total_quizzes'] or 0
    passed_quizzes_count = QuizAttempt.objects.filter(user=user, passed=True).count()

    # Overall progress percentage
    if enrolled_courses_count > 0:
        avg_progress = round(sum([c['progress'] for c in enrolled_courses_data]) / enrolled_courses_count, 1)
    else:
        avg_progress = 0.0

    remaining_lessons_count = max(0, total_lessons_in_enrolled - completed_lessons_count)

    # 4. Learning Rank / Gamification Level & XP System
    user_achievements = list(UserAchievement.objects.filter(user=user).select_related('achievement').order_by('-earned_at'))
    achievements_count = len(user_achievements)

    # XP formula: 50/lesson, 100/lab, 75/passed quiz, 50/achievement
    current_xp = (
        (completed_lessons_count * 50) +
        (completed_labs_count * 100) +
        (passed_quizzes_count * 75) +
        (achievements_count * 50)
    )

    if current_xp < 200:
        rank_title = "Cadet Recruit"
        rank_level = 1
        rank_badge_class = "badge-beginner"
        next_rank_title = "Junior Security Analyst"
        next_rank_xp = 200
        current_rank_base_xp = 0
    elif current_xp < 500:
        rank_title = "Junior Security Analyst"
        rank_level = 2
        rank_badge_class = "badge-intermediate"
        next_rank_title = "Cyber Defense Specialist"
        next_rank_xp = 500
        current_rank_base_xp = 200
    elif current_xp < 1000:
        rank_title = "Cyber Defense Specialist"
        rank_level = 3
        rank_badge_class = "badge-advanced"
        next_rank_title = "Elite Ethical Hacker"
        next_rank_xp = 1000
        current_rank_base_xp = 500
    else:
        rank_title = "Elite Ethical Hacker"
        rank_level = 4
        rank_badge_class = "badge-expert"
        next_rank_title = "Master Cryptographer"
        next_rank_xp = 2000
        current_rank_base_xp = 1000

    xp_in_level = max(0, current_xp - current_rank_base_xp)
    xp_level_range = max(1, next_rank_xp - current_rank_base_xp)
    level_progress_percent = min(100, round((xp_in_level / xp_level_range) * 100, 1))

    # 5. Weekly Activity & Consecutive Streak
    today = now.date()
    weekly_labels = []
    weekly_lessons = []
    weekly_labs = []
    weekly_quizzes = []
    weekly_total = []
    days_data = []
    streak_active_today = False

    for i in range(6, -1, -1):
        day_date = today - timedelta(days=i)
        day_label = day_date.strftime('%a')
        day_full = day_date.strftime('%b %d')

        day_lesson_count = LessonProgress.objects.filter(
            user=user, completed=True, completed_at__date=day_date
        ).count()
        day_lab_count = LabProgress.objects.filter(
            user=user, completed=True, completed_at__date=day_date
        ).count()
        day_quiz_count = QuizAttempt.objects.filter(
            user=user, started_at__date=day_date
        ).count()

        day_total = day_lesson_count + day_lab_count + day_quiz_count
        if i == 0 and day_total > 0:
            streak_active_today = True

        weekly_labels.append(day_label)
        weekly_lessons.append(day_lesson_count)
        weekly_labs.append(day_lab_count)
        weekly_quizzes.append(day_quiz_count)
        weekly_total.append(day_total)

        days_data.append({
            'date': day_date,
            'label': day_label,
            'full_label': day_full,
            'total': day_total,
            'active': day_total > 0,
            'is_today': i == 0,
        })

    # Consecutive streak count
    consecutive_streak = 0
    check_date = today if streak_active_today else today - timedelta(days=1)
    for _ in range(30):
        act_count = (
            LessonProgress.objects.filter(user=user, completed=True, completed_at__date=check_date).count() +
            LabProgress.objects.filter(user=user, completed=True, completed_at__date=check_date).count() +
            QuizAttempt.objects.filter(user=user, started_at__date=check_date).count()
        )
        if act_count > 0:
            consecutive_streak += 1
            check_date -= timedelta(days=1)
        else:
            break

    # 6. Unified Recent Activities Stream
    recent_activities = []

    for lp in LessonProgress.objects.filter(user=user, completed=True).select_related('lesson', 'course').order_by('-completed_at')[:6]:
        recent_activities.append({
            'type': 'lesson',
            'icon': 'bi-journal-check',
            'title': f'Completed: {lp.lesson.title}',
            'subtitle': lp.course.title,
            'badge': '+50 XP',
            'badge_class': 'badge-beginner',
            'time': lp.completed_at or lp.course.created_at,
            'url': f'/courses/{lp.course.slug}/lessons/{lp.lesson.id}/',
        })

    for qa in QuizAttempt.objects.filter(user=user).select_related('quiz', 'quiz__course').order_by('-started_at')[:6]:
        recent_activities.append({
            'type': 'quiz',
            'icon': 'bi-patch-question-fill',
            'title': f'Quiz: {qa.quiz.title}',
            'subtitle': f'{qa.quiz.course.title} • Score: {qa.score}%',
            'badge': 'Passed' if qa.passed else 'Failed',
            'badge_class': 'badge-beginner' if qa.passed else 'badge-advanced',
            'time': qa.completed_at or qa.started_at,
            'url': f'/quizzes/{qa.quiz.id}/',
        })

    for labp in LabProgress.objects.filter(user=user, completed=True).select_related('lab').order_by('-completed_at')[:6]:
        recent_activities.append({
            'type': 'lab',
            'icon': 'bi-cpu-fill',
            'title': f'Completed Lab: {labp.lab.title}',
            'subtitle': f'Hands-on Lab ({labp.lab.get_difficulty_display()})',
            'badge': '+100 XP',
            'badge_class': 'badge-intermediate',
            'time': labp.completed_at or labp.last_attempt,
            'url': f'/labs/{labp.lab.slug}/',
        })

    for ua in user_achievements[:6]:
        recent_activities.append({
            'type': 'achievement',
            'icon': 'bi-trophy-fill',
            'title': f'Unlocked: {ua.achievement.name}',
            'subtitle': ua.achievement.description,
            'badge': '+50 XP',
            'badge_class': 'badge-advanced',
            'time': ua.earned_at,
            'url': '#achievements-section',
        })

    recent_activities.sort(key=lambda x: x['time'] or now, reverse=True)
    recent_activities = recent_activities[:8]

    # 7. Recommended Courses (not yet enrolled)
    recommended_courses = (
        Course.objects.filter(is_published=True)
        .exclude(id__in=enrolled_course_ids)
        .select_related('category')[:4]
    )

    # 8. Recommended Labs
    completed_lab_ids = set(LabProgress.objects.filter(user=user, completed=True).values_list('lab_id', flat=True))
    recommended_labs = Lab.objects.filter(is_published=True).exclude(id__in=completed_lab_ids)[:3]

    # 9. Upcoming Learning Goals
    goals = []
    if next_up_lesson and next_up_course:
        goals.append({
            'title': f'Complete Lesson: "{next_up_lesson.title}"',
            'category': 'Next Lesson',
            'badge': f'{next_up_lesson.duration_mins} mins',
            'badge_class': 'badge-intermediate',
            'description': f'Next scheduled module in {next_up_course.title}',
            'url': f'/courses/{next_up_course.slug}/lessons/{next_up_lesson.id}/',
            'icon': 'bi-play-circle-fill',
            'color': '#06B6D4',
        })

    unpassed_quiz = Quiz.objects.filter(course_id__in=enrolled_course_ids).exclude(
        attempts__user=user, attempts__passed=True
    ).select_related('course').first()
    if unpassed_quiz:
        goals.append({
            'title': f'Pass {unpassed_quiz.title}',
            'category': 'Knowledge Check',
            'badge': f'Min {unpassed_quiz.passing_score}%',
            'badge_class': 'badge-beginner',
            'description': f'Assessment for {unpassed_quiz.course.title}',
            'url': f'/quizzes/{unpassed_quiz.id}/',
            'icon': 'bi-patch-question-fill',
            'color': '#8B5CF6',
        })

    next_lab = recommended_labs.first()
    if next_lab:
        goals.append({
            'title': f'Simulate: {next_lab.title}',
            'category': 'Virtual Lab',
            'badge': f'{next_lab.get_difficulty_display()}',
            'badge_class': 'badge-advanced',
            'description': 'Hands-on browser vulnerability simulation exercise.',
            'url': f'/labs/{next_lab.slug}/',
            'icon': 'bi-cpu-fill',
            'color': '#10B981',
        })

    goals.append({
        'title': f'Promote to: {next_rank_title}',
        'category': 'Rank Progression',
        'badge': f'{next_rank_xp - current_xp} XP Left',
        'badge_class': 'badge-intermediate',
        'description': f'Complete practical labs & quizzes to level up from Level {rank_level}.',
        'url': '#rank-section',
        'icon': 'bi-shield-check',
        'color': '#F59E0B',
    })

    # 10. Student Notifications
    notifications = []
    if achievements_count > 0:
        latest_ach = user_achievements[0]
        notifications.append({
            'title': f'Achievement: {latest_ach.achievement.name}',
            'message': latest_ach.achievement.description,
            'time': latest_ach.earned_at.strftime('%b %d'),
            'icon': 'bi-trophy-fill',
            'color': '#06B6D4',
            'is_new': True,
        })
    if consecutive_streak > 0:
        notifications.append({
            'title': f'{consecutive_streak}-Day Study Streak',
            'message': 'Keep logging in and completing cybersecurity exercises daily!',
            'time': 'Today',
            'icon': 'bi-fire',
            'color': '#F59E0B',
            'is_new': True,
        })
    if next_up_lesson and next_up_course:
        notifications.append({
            'title': f'Continue {next_up_course.title}',
            'message': f'Lesson waiting: "{next_up_lesson.title}" ({next_up_lesson.duration_mins} mins)',
            'time': 'Active',
            'icon': 'bi-journal-bookmark-fill',
            'color': '#3B82F6',
            'is_new': False,
        })
    notifications.append({
        'title': 'New Security Labs Available',
        'message': 'Hands-on SQLi, XSS, and IDOR interactive simulations are ready.',
        'time': 'Recent',
        'icon': 'bi-shield-shaded',
        'color': '#10B981',
        'is_new': False,
    })

    # 11. Search Catalog JSON for Instant Topbar Search
    catalog_items = []
    for c in Course.objects.filter(is_published=True).select_related('category'):
        catalog_items.append({
            'title': c.title,
            'type': 'Course',
            'category': c.category.name if c.category else 'General',
            'difficulty': c.get_difficulty_display(),
            'url': f'/courses/{c.slug}/',
            'icon': 'bi-journal-code',
        })
    for l in Lesson.objects.select_related('course'):
        catalog_items.append({
            'title': l.title,
            'type': 'Lesson',
            'category': l.course.title,
            'difficulty': f'{l.duration_mins} mins',
            'url': f'/courses/{l.course.slug}/lessons/{l.id}/',
            'icon': 'bi-file-earmark-text',
        })
    for lab in Lab.objects.filter(is_published=True):
        catalog_items.append({
            'title': lab.title,
            'type': 'Lab',
            'category': 'Virtual Lab',
            'difficulty': lab.get_difficulty_display(),
            'url': f'/labs/{lab.slug}/',
            'icon': 'bi-cpu',
        })

    context = {
        'greeting': greeting,
        'student_name': user.first_name or user.username,
        'enrolled_courses': enrolled_courses_data,
        'enrolled_courses_count': enrolled_courses_count,
        'completed_courses_count': completed_courses_count,
        'completed_lessons_count': completed_lessons_count,
        'remaining_lessons_count': remaining_lessons_count,
        'total_lessons_in_enrolled': total_lessons_in_enrolled,
        'completed_labs_count': completed_labs_count,
        'learning_hours': learning_hours,
        'quiz_avg_score': quiz_avg_score,
        'total_quiz_attempts': total_quiz_attempts,
        'avg_progress': avg_progress,
        'next_up_lesson': next_up_lesson,
        'next_up_course': next_up_course,

        # Gamification / Rank
        'current_xp': current_xp,
        'rank_title': rank_title,
        'rank_level': rank_level,
        'rank_badge_class': rank_badge_class,
        'next_rank_title': next_rank_title,
        'next_rank_xp': next_rank_xp,
        'level_progress_percent': level_progress_percent,
        'user_achievements': user_achievements,
        'achievements_count': achievements_count,

        # Streak & Weekly Chart Data
        'consecutive_streak': consecutive_streak,
        'days_data': days_data,
        'weekly_labels_json': json.dumps(weekly_labels),
        'weekly_lessons_json': json.dumps(weekly_lessons),
        'weekly_labs_json': json.dumps(weekly_labs),
        'weekly_quizzes_json': json.dumps(weekly_quizzes),
        'weekly_total_json': json.dumps(weekly_total),

        # Feed & Recommendations
        'recent_activities': recent_activities,
        'recommended_courses': recommended_courses,
        'recommended_labs': recommended_labs,
        'goals': goals,
        'notifications': notifications,
        'unread_notifications_count': sum(1 for n in notifications if n.get('is_new')),
        'search_catalog_json': json.dumps(catalog_items),
    }

    return render(request, 'dashboard/student_dashboard.html', context)


@user_passes_test(lambda u: u.is_authenticated and u.is_platform_admin, login_url='login')
def admin_dashboard_view(request):
    total_students = User.objects.filter(role=User.ROLE_STUDENT).count()
    total_courses = Course.objects.count()
    total_labs = Lab.objects.count()
    total_quizzes = Quiz.objects.count()
    recent_users = User.objects.order_by('-date_joined')[:10]
    unread_feedback_count = Feedback.objects.filter(is_read=False).count()
    feedbacks = Feedback.objects.order_by('-created_at')[:5]

    return render(request, 'dashboard/admin_dashboard.html', {
        'total_students': total_students,
        'total_courses': total_courses,
        'total_labs': total_labs,
        'total_quizzes': total_quizzes,
        'recent_users': recent_users,
        'unread_feedback_count': unread_feedback_count,
        'feedbacks': feedbacks,
    })


# ==============================================================================
# PAGE 09 — NOTIFICATIONS & LEARNING ACTIVITY
# ==============================================================================

@login_required
def notifications_view(request):
    """
    Dedicated Notification Center for CyberLab Ethiopia students.
    Provides filter by read/unread status, category filtering, and direct navigation.
    """
    user = request.user
    filter_status = request.GET.get('status', 'all')
    filter_type = request.GET.get('type', 'all')

    user_notifs = Notification.objects.filter(user=user)
    total_count = user_notifs.count()
    unread_count = user_notifs.filter(is_read=False).count()
    read_count = user_notifs.filter(is_read=True).count()

    qs = user_notifs
    if filter_status == 'unread':
        qs = qs.filter(is_read=False)
    elif filter_status == 'read':
        qs = qs.filter(is_read=True)

    if filter_type != 'all':
        qs = qs.filter(notification_type=filter_type)

    # Calculate type counts for badges
    type_counts = {}
    for code, _ in Notification.TYPE_CHOICES:
        type_counts[code] = user_notifs.filter(notification_type=code).count()

    return render(request, 'pages/notifications.html', {
        'notifications': qs,
        'filter_status': filter_status,
        'filter_type': filter_type,
        'total_count': total_count,
        'unread_count': unread_count,
        'read_count': read_count,
        'type_choices': Notification.TYPE_CHOICES,
        'type_counts': type_counts,
    })


@login_required
def mark_notification_read(request, notification_id):
    """
    Mark an individual notification as read.
    Validates ownership to prevent cross-student tampering.
    """
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)

    notification = get_object_or_404(Notification, id=notification_id, user=request.user)
    notification.is_read = True
    notification.save()

    unread_count = Notification.objects.filter(user=request.user, is_read=False).count()

    if request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.content_type == 'application/json':
        return JsonResponse({
            'status': 'ok',
            'notification_id': notification.id,
            'is_read': True,
            'unread_count': unread_count
        })

    messages.success(request, 'Notification marked as read.')
    return redirect(request.META.get('HTTP_REFERER') or 'notifications')


@login_required
def mark_all_notifications_read(request):
    """
    Bulk marks all unread notifications as read for current student.
    """
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)

    updated = Notification.objects.filter(user=request.user, is_read=False).update(is_read=True)

    if request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.content_type == 'application/json':
        return JsonResponse({
            'status': 'ok',
            'updated_count': updated,
            'unread_count': 0
        })

    messages.success(request, f'Marked {updated} notifications as read.')
    return redirect(request.META.get('HTTP_REFERER') or 'notifications')


@login_required
def delete_notification(request, notification_id):
    """
    Deletes an individual notification.
    Enforces user isolation.
    """
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)

    notification = get_object_or_404(Notification, id=notification_id, user=request.user)
    notification.delete()

    unread_count = Notification.objects.filter(user=request.user, is_read=False).count()

    if request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.content_type == 'application/json':
        return JsonResponse({
            'status': 'ok',
            'deleted_id': notification_id,
            'unread_count': unread_count
        })

    messages.success(request, 'Notification deleted.')
    return redirect(request.META.get('HTTP_REFERER') or 'notifications')


@login_required
def clear_read_notifications(request):
    """
    Bulk removes all read notifications for current student.
    """
    if request.method != 'POST':
        return JsonResponse({'error': 'Method not allowed'}, status=405)

    deleted_count, _ = Notification.objects.filter(user=request.user, is_read=True).delete()
    messages.success(request, f'Cleared {deleted_count} read notifications.')
    return redirect('notifications')


@login_required
def activity_timeline_view(request):
    """
    Student learning activity timeline.
    Shows chronological sequence of courses enrolled, lessons completed,
    quizzes taken, practical labs solved, and achievements earned.
    """
    user = request.user
    category = request.GET.get('category', 'all')
    time_filter = request.GET.get('time', 'all')

    user_activities = StudentActivity.objects.filter(user=user)
    now = timezone.now()

    qs = user_activities
    if time_filter == 'today':
        start_of_day = now.replace(hour=0, minute=0, second=0, microsecond=0)
        qs = qs.filter(created_at__gte=start_of_day)
    elif time_filter == '7d':
        qs = qs.filter(created_at__gte=now - timedelta(days=7))
    elif time_filter == '30d':
        qs = qs.filter(created_at__gte=now - timedelta(days=30))

    if category != 'all':
        qs = qs.filter(activity_type=category)

    # Summary metrics
    total_activities = user_activities.count()
    enrollments_count = user_activities.filter(activity_type=StudentActivity.TYPE_ENROLLMENT).count()
    lessons_count = user_activities.filter(activity_type=StudentActivity.TYPE_LESSON).count()
    quizzes_count = user_activities.filter(activity_type=StudentActivity.TYPE_QUIZ).count()
    labs_count = user_activities.filter(activity_type=StudentActivity.TYPE_LAB).count()
    achievements_count = user_activities.filter(activity_type=StudentActivity.TYPE_ACHIEVEMENT).count()

    return render(request, 'pages/activity_timeline.html', {
        'activities': qs,
        'category': category,
        'time_filter': time_filter,
        'total_activities': total_activities,
        'enrollments_count': enrollments_count,
        'lessons_count': lessons_count,
        'quizzes_count': quizzes_count,
        'labs_count': labs_count,
        'achievements_count': achievements_count,
        'category_choices': StudentActivity.TYPE_CHOICES,
    })

