from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.contrib.auth import get_user_model
from courses.models import Course, Lesson, Module, Category
from quizzes.models import Quiz, QuizAttempt
from labs.models import Lab, LabProgress
from progress.models import Enrollment, LessonProgress, Achievement, UserAchievement, Feedback

User = get_user_model()


def home_view(request):
    featured_courses = Course.objects.filter(is_published=True).select_related('category')[:6]
    total_courses = Course.objects.filter(is_published=True).count()
    total_students = User.objects.filter(role=User.ROLE_STUDENT).count()
    total_labs = Lab.objects.filter(is_published=True).count()
    recent_labs = Lab.objects.filter(is_published=True)[:3]

    return render(request, 'pages/home.html', {
        'featured_courses': featured_courses,
        'total_courses': total_courses,
        'total_students': total_students,
        'total_labs': total_labs,
        'recent_labs': recent_labs,
    })


def about_view(request):
    return render(request, 'pages/about.html')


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
    if request.user.is_platform_admin:
        return redirect('admin_dashboard')

    enrollments = Enrollment.objects.filter(user=request.user).select_related('course')
    completed_lessons_count = LessonProgress.objects.filter(user=request.user, completed=True).count()
    completed_labs_count = LabProgress.objects.filter(user=request.user, completed=True).count()
    quiz_attempts = QuizAttempt.objects.filter(user=request.user).select_related('quiz')[:5]
    user_achievements = UserAchievement.objects.filter(user=request.user).select_related('achievement')

    # Overall progress calculation
    total_enrolled = enrollments.count()
    avg_progress = 0
    if total_enrolled > 0:
        avg_progress = round(sum([float(e.progress) for e in enrollments]) / total_enrolled, 1)

    return render(request, 'dashboard/student_dashboard.html', {
        'enrollments': enrollments,
        'completed_lessons_count': completed_lessons_count,
        'completed_labs_count': completed_labs_count,
        'quiz_attempts': quiz_attempts,
        'user_achievements': user_achievements,
        'avg_progress': avg_progress,
    })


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
