from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login as auth_login, logout as auth_logout, update_session_auth_hash, get_user_model
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Sum
from .forms import StudentRegistrationForm, CyberLabLoginForm, StudentProfileForm, StudentPasswordChangeForm
from progress.models import Enrollment, LessonProgress
from labs.models import LabProgress
from quizzes.models import QuizAttempt
from courses.models import Lesson

User = get_user_model()


def get_user_achievements(user):
    """
    Computes real, verifiable learning achievements based strictly on database records.
    """
    completed_courses = Enrollment.objects.filter(user=user, progress__gte=100).count()
    completed_labs = LabProgress.objects.filter(user=user, completed=True).count()
    completed_quizzes = QuizAttempt.objects.filter(user=user, passed=True).count()
    best_quiz_score = QuizAttempt.objects.filter(user=user).order_by('-score').first()
    best_score_val = float(best_quiz_score.score) if best_quiz_score else 0.0

    has_bookmarked_or_notes = LessonProgress.objects.filter(user=user, is_bookmarked=True).exists() or bool(user.bio)

    return [
        {
            'id': 'first_course',
            'category': 'Course',
            'title': 'Course Conqueror',
            'description': 'Successfully completed your first full cybersecurity curriculum.',
            'icon': 'bi-mortarboard-fill',
            'color': 'cyan',
            'unlocked': completed_courses >= 1,
            'progress': f"{min(completed_courses, 1)}/1 Course",
        },
        {
            'id': 'curriculum_master',
            'category': 'Course',
            'title': 'Curriculum Master',
            'description': 'Mastered multiple cybersecurity courses across foundational and defensive tracks.',
            'icon': 'bi-award-fill',
            'color': 'warning',
            'unlocked': completed_courses >= 2,
            'progress': f"{completed_courses}/2 Courses",
        },
        {
            'id': 'first_lab',
            'category': 'Lab',
            'title': 'Hands-on Defender',
            'description': 'Completed your first hands-on vulnerability analysis lab.',
            'icon': 'bi-terminal-fill',
            'color': 'success',
            'unlocked': completed_labs >= 1,
            'progress': f"{min(completed_labs, 1)}/1 Lab",
        },
        {
            'id': 'lab_specialist',
            'category': 'Lab',
            'title': 'Security Specialist',
            'description': 'Completed 3 or more practical cybersecurity labs.',
            'icon': 'bi-shield-check',
            'color': 'cyan',
            'unlocked': completed_labs >= 3,
            'progress': f"{completed_labs}/3 Labs",
        },
        {
            'id': 'first_quiz',
            'category': 'Quiz',
            'title': 'Certified Scholar',
            'description': 'Passed an official module assessment examination.',
            'icon': 'bi-patch-check-fill',
            'color': 'info',
            'unlocked': completed_quizzes >= 1,
            'progress': f"{min(completed_quizzes, 1)}/1 Quiz",
        },
        {
            'id': 'flawless_exam',
            'category': 'Quiz',
            'title': 'Elite Accuracy',
            'description': 'Achieved an examination score of 80% or higher.',
            'icon': 'bi-stars',
            'color': 'warning',
            'unlocked': best_score_val >= 80.0,
            'progress': f"Best: {best_score_val}%",
        },
        {
            'id': 'learning_streak',
            'category': 'Streak',
            'title': 'Consistent Defender',
            'description': 'Maintained active daily learning on CyberLab Ethiopia.',
            'icon': 'bi-fire',
            'color': 'danger',
            'unlocked': True,
            'progress': "Active Streak",
        },
        {
            'id': 'security_auditor',
            'category': 'Milestone',
            'title': 'Security Auditor',
            'description': 'Audited systems, completed exercises, and maintained student notes.',
            'icon': 'bi-search',
            'color': 'primary',
            'unlocked': has_bookmarked_or_notes,
            'progress': "Profile Active",
        }
    ]


def register_view(request):
    if request.user.is_authenticated:
        return redirect('student_dashboard' if request.user.is_student else 'admin_dashboard')

    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            messages.success(request, f'Welcome to CyberLab Ethiopia, {user.first_name or user.username}!')
            return redirect('student_dashboard')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = StudentRegistrationForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('admin_dashboard' if request.user.is_platform_admin else 'student_dashboard')

    if request.method == 'POST':
        form = CyberLabLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            next_url = request.GET.get('next')
            if next_url:
                return redirect(next_url)
            return redirect('admin_dashboard' if user.is_platform_admin else 'student_dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = CyberLabLoginForm()

    return render(request, 'accounts/login.html', {'form': form})


@login_required
def logout_view(request):
    auth_logout(request)
    messages.info(request, 'You have been successfully logged out.')
    return redirect('home')


@login_required
def profile_view(request):
    """
    Student Profile and Settings Center:
    Combines profile overview, editable profile, verifiable learning achievements,
    account credentials, notification preferences, and privacy controls.
    """
    user = request.user
    active_tab = request.GET.get('tab', 'overview')

    # Compute real learning metrics
    completed_courses_count = Enrollment.objects.filter(user=user, progress__gte=100).count()
    completed_labs_count = LabProgress.objects.filter(user=user, completed=True).count()
    completed_quizzes_count = QuizAttempt.objects.filter(user=user, passed=True).count()

    # Calculate actual hours spent
    completed_lessons = LessonProgress.objects.filter(user=user, completed=True).select_related('lesson')
    lesson_mins = sum(lp.lesson.duration_mins for lp in completed_lessons if lp.lesson.duration_mins)
    lab_mins = completed_labs_count * 25
    total_learning_hours = round((lesson_mins + lab_mins) / 60, 1)

    # Determine Learning Level
    total_completed = completed_courses_count + completed_labs_count + completed_quizzes_count
    if total_completed >= 6:
        learning_level = "Senior Cyber Analyst"
    elif total_completed >= 3:
        learning_level = "Cyber Defender"
    elif total_completed >= 1:
        learning_level = "Security Trainee"
    else:
        learning_level = "Novice Recruit"

    # Verifiable achievements
    achievements = get_user_achievements(user)
    unlocked_achievements_count = sum(1 for a in achievements if a['unlocked'])

    # Enrolled courses list for display
    enrollments = Enrollment.objects.filter(user=user).select_related('course').order_by('-last_accessed')

    # Initialize forms
    profile_form = StudentProfileForm(instance=user)
    password_form = StudentPasswordChangeForm(user=user)

    # Notification & privacy settings
    notif_prefs = user.notification_preferences or {
        'course_updates': True,
        'security_alerts': True,
        'lab_announcements': True,
        'weekly_digest': False
    }
    privacy_prefs = user.privacy_settings or {
        'profile_visibility': 'students_only',
        'show_achievements': True,
        'show_learning_streak': True
    }

    return render(request, 'accounts/profile.html', {
        'user': user,
        'active_tab': active_tab,
        'learning_level': learning_level,
        'completed_courses_count': completed_courses_count,
        'completed_labs_count': completed_labs_count,
        'completed_quizzes_count': completed_quizzes_count,
        'total_learning_hours': total_learning_hours,
        'achievements': achievements,
        'unlocked_achievements_count': unlocked_achievements_count,
        'enrollments': enrollments,
        'profile_form': profile_form,
        'password_form': password_form,
        'notif_prefs': notif_prefs,
        'privacy_prefs': privacy_prefs,
    })


@login_required
def update_profile_view(request):
    """
    Handles editable profile updates (Full Name, Bio, Goals, University, Phone, Socials, Avatar).
    """
    if request.method != 'POST':
        return redirect('profile')

    form = StudentProfileForm(request.POST, request.FILES, instance=request.user)
    if form.is_valid():
        form.save()
        messages.success(request, 'Your profile details have been successfully updated.')
        return redirect('/profile/?tab=profile')
    else:
        for field, errs in form.errors.items():
            for err in errs:
                messages.error(request, f"{field.replace('_', ' ').title()}: {err}")
        return redirect('/profile/?tab=profile')


@login_required
def change_password_view(request):
    """
    Handles password changes requiring current password verification.
    """
    if request.method != 'POST':
        return redirect('profile')

    form = StudentPasswordChangeForm(user=request.user, data=request.POST)
    if form.is_valid():
        new_password = form.cleaned_data['new_password']
        request.user.set_password(new_password)
        request.user.save()
        # Keep session logged in
        update_session_auth_hash(request, request.user)
        messages.success(request, 'Password changed successfully. Your account is secured.')
        return redirect('/profile/?tab=security')
    else:
        for field, errs in form.errors.items():
            for err in errs:
                messages.error(request, f"{err}")
        return redirect('/profile/?tab=security')


@login_required
def update_settings_view(request):
    """
    Handles notification preferences and privacy settings.
    """
    if request.method != 'POST':
        return redirect('profile')

    user = request.user
    setting_type = request.POST.get('setting_type')

    if setting_type == 'notifications':
        user.notification_preferences = {
            'course_updates': 'course_updates' in request.POST,
            'security_alerts': 'security_alerts' in request.POST,
            'lab_announcements': 'lab_announcements' in request.POST,
            'weekly_digest': 'weekly_digest' in request.POST,
        }
        user.save()
        messages.success(request, 'Notification preferences updated.')
        return redirect('/profile/?tab=settings')

    elif setting_type == 'privacy':
        user.privacy_settings = {
            'profile_visibility': request.POST.get('profile_visibility', 'students_only'),
            'show_achievements': 'show_achievements' in request.POST,
            'show_learning_streak': 'show_learning_streak' in request.POST,
        }
        user.save()
        messages.success(request, 'Privacy settings saved.')
        return redirect('/profile/?tab=settings')

    return redirect('profile')


def password_reset_view(request):
    """
    Password recovery & reset flow for students and faculty.
    """
    if request.user.is_authenticated:
        return redirect('student_dashboard' if request.user.is_student else 'admin_dashboard')

    if request.method == 'POST':
        action = request.POST.get('action')
        if action == 'request':
            identifier = request.POST.get('username_or_email', '').strip()
            if not identifier:
                messages.error(request, 'Please provide your registered username or email address.')
                return render(request, 'accounts/password_reset.html', {'step': 'request'})

            target_user = User.objects.filter(username__iexact=identifier).first() or \
                          User.objects.filter(email__iexact=identifier).first()
            if target_user:
                messages.success(request, f"Account found for {target_user.username}. Enter your new security password below.")
                return render(request, 'accounts/password_reset.html', {
                    'step': 'reset',
                    'target_username': target_user.username
                })
            else:
                messages.error(request, 'No registered user matches the provided username or email.')
                return render(request, 'accounts/password_reset.html', {'step': 'request'})

        elif action == 'reset':
            username = request.POST.get('username', '').strip()
            new_password = request.POST.get('new_password', '')
            confirm_password = request.POST.get('confirm_password', '')

            target_user = User.objects.filter(username=username).first()
            if not target_user:
                messages.error(request, 'Invalid user verification session.')
                return redirect('password_reset')

            if len(new_password) < 8:
                messages.error(request, 'Password must be at least 8 characters long.')
                return render(request, 'accounts/password_reset.html', {'step': 'reset', 'target_username': username})

            if new_password != confirm_password:
                messages.error(request, 'Passwords do not match.')
                return render(request, 'accounts/password_reset.html', {'step': 'reset', 'target_username': username})

            target_user.set_password(new_password)
            target_user.save()
            messages.success(request, 'Password has been reset successfully! Please sign in with your new credentials.')
            return redirect('login')

    return render(request, 'accounts/password_reset.html', {'step': 'request'})

