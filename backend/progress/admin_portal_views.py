import json
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from django.contrib import messages
from django.http import JsonResponse
from django.utils import timezone
from django.utils.text import slugify
from django.db.models import Count, Avg, Sum, Q

from accounts.models import User
from courses.models import Course, Category, Module, Lesson
from labs.models import Lab, LabTask, LabProgress
from quizzes.models import Quiz, Question, AnswerOption, QuizAttempt
from progress.models import Enrollment, LessonProgress, Feedback, AuditLog


def is_admin(user):
    return user.is_authenticated and (user.is_superuser or getattr(user, 'role', '') == 'admin' or user.is_staff)


def log_admin_activity(user, action, target_type, target_id, description, request=None):
    ip = None
    if request:
        ip = request.META.get('HTTP_X_FORWARDED_FOR', request.META.get('REMOTE_ADDR', ''))
        if ip and ',' in ip:
            ip = ip.split(',')[0].strip()
    return AuditLog.objects.create(
        user=user,
        action=action,
        target_type=target_type,
        target_id=str(target_id),
        description=description,
        ip_address=ip or None
    )


@user_passes_test(is_admin, login_url='login')
def admin_portal_view(request):
    """
    Main CyberLab Administrator Portal:
    Manages platform overview, users, courses, labs, quizzes, deep analytics, and audit logs.
    """
    tab = request.GET.get('tab', 'overview').strip()

    # Base Metrics
    total_students = User.objects.filter(role=User.ROLE_STUDENT).count()
    active_students = User.objects.filter(role=User.ROLE_STUDENT, is_active=True).count()
    total_courses = Course.objects.count()
    total_lessons = Lesson.objects.count()
    total_labs = Lab.objects.count()
    total_quizzes = Quiz.objects.count()
    total_quiz_attempts = QuizAttempt.objects.count()
    total_enrollments = Enrollment.objects.count()
    completed_enrollments = Enrollment.objects.filter(progress__gte=100).count()
    avg_completion_rate = round((completed_enrollments / total_enrollments * 100), 1) if total_enrollments else 0.0

    # Quick overview feed items
    recent_users = User.objects.order_by('-date_joined')[:8]
    recent_audit_logs = AuditLog.objects.select_related('user').order_by('-created_at')[:10]
    recent_feedback = Feedback.objects.order_by('-created_at')[:5]
    unread_feedback_count = Feedback.objects.filter(is_read=False).count()
    recent_attempts = QuizAttempt.objects.select_related('user', 'quiz').order_by('-started_at')[:8]

    # Chart 1: Course Popularity & Completion Chart
    courses_qs = Course.objects.annotate(
        enr_count=Count('enrollments')
    ).order_by('-enr_count')[:6]
    course_chart_labels = [c.title[:20] for c in courses_qs]
    course_chart_enrollments = [c.enr_count for c in courses_qs]
    course_chart_completions = [
        c.enrollments.filter(progress__gte=100).count() for c in courses_qs
    ]

    # Chart 2: Quiz Assessment Performance (Pass vs Fail)
    passed_quiz_count = QuizAttempt.objects.filter(passed=True).count()
    failed_quiz_count = QuizAttempt.objects.filter(passed=False).count()

    # Chart 3: Lab Completion Distribution
    labs_qs = Lab.objects.annotate(
        completed_count=Count('user_progress', filter=Q(user_progress__completed=True))
    ).order_by('sort_order')
    lab_chart_labels = [l.title[:18] for l in labs_qs]
    lab_chart_completions = [l.completed_count for l in labs_qs]

    # -----------------------------
    # TAB 2: USER MANAGEMENT DATA
    # -----------------------------
    users_list = []
    user_search = request.GET.get('user_q', '').strip()
    user_role_filter = request.GET.get('user_role', '').strip()
    user_status_filter = request.GET.get('user_status', '').strip()

    if tab == 'users':
        u_qs = User.objects.all().order_by('-date_joined')
        if user_search:
            u_qs = u_qs.filter(
                Q(username__icontains=user_search) |
                Q(first_name__icontains=user_search) |
                Q(last_name__icontains=user_search) |
                Q(email__icontains=user_search) |
                Q(university__icontains=user_search)
            )
        if user_role_filter:
            u_qs = u_qs.filter(role=user_role_filter)
        if user_status_filter == 'active':
            u_qs = u_qs.filter(is_active=True)
        elif user_status_filter == 'inactive':
            u_qs = u_qs.filter(is_active=False)

        # Annotate user learning stats
        for u in u_qs[:50]:
            users_list.append({
                'user': u,
                'enrolled_count': u.enrollments.count(),
                'completed_labs': u.lab_progress.filter(completed=True).count(),
                'quiz_attempts': u.quiz_attempts.count(),
            })

    # -----------------------------
    # TAB 3: COURSE MANAGEMENT DATA
    # -----------------------------
    courses_list = []
    all_categories = Category.objects.all().order_by('name')
    if tab == 'courses':
        c_search = request.GET.get('course_q', '').strip()
        c_qs = Course.objects.select_related('category').prefetch_related('lessons', 'enrollments').order_by('sort_order')
        if c_search:
            c_qs = c_qs.filter(Q(title__icontains=c_search) | Q(description__icontains=c_search))
        for c in c_qs:
            courses_list.append({
                'course': c,
                'lesson_count': c.lessons.count(),
                'enrollment_count': c.enrollments.count(),
                'completion_count': c.enrollments.filter(progress__gte=100).count(),
            })

    # -----------------------------
    # TAB 4: LAB MANAGEMENT DATA
    # -----------------------------
    labs_list = []
    if tab == 'labs':
        l_search = request.GET.get('lab_q', '').strip()
        l_qs = Lab.objects.prefetch_related('tasks', 'user_progress').order_by('sort_order')
        if l_search:
            l_qs = l_qs.filter(Q(title__icontains=l_search) | Q(category__icontains=l_search))
        for l in l_qs:
            labs_list.append({
                'lab': l,
                'task_count': l.tasks.count(),
                'completions': l.user_progress.filter(completed=True).count(),
            })

    # -----------------------------
    # TAB 5: QUIZ MANAGEMENT DATA
    # -----------------------------
    quizzes_list = []
    all_attempts_list = []
    if tab == 'quizzes':
        q_qs = Quiz.objects.select_related('course').prefetch_related('questions', 'attempts').order_by('-created_at')
        for q in q_qs:
            quizzes_list.append({
                'quiz': q,
                'question_count': q.questions.count(),
                'attempt_count': q.attempts.count(),
                'pass_count': q.attempts.filter(passed=True).count(),
            })
        all_attempts_list = QuizAttempt.objects.select_related('user', 'quiz').order_by('-started_at')[:40]

    # -----------------------------
    # TAB 6: AUDIT LOGS DATA
    # -----------------------------
    audit_logs_list = []
    if tab == 'audit':
        audit_logs_list = AuditLog.objects.select_related('user').order_by('-created_at')[:100]

    # -----------------------------
    # TAB 7: FEEDBACK MANAGEMENT
    # -----------------------------
    all_feedback_list = []
    if tab == 'feedback':
        all_feedback_list = Feedback.objects.select_related('user').order_by('-created_at')[:100]

    context = {
        'tab': tab,
        # Metrics
        'total_students': total_students,
        'active_students': active_students,
        'total_courses': total_courses,
        'total_lessons': total_lessons,
        'total_labs': total_labs,
        'total_quizzes': total_quizzes,
        'total_quiz_attempts': total_quiz_attempts,
        'total_enrollments': total_enrollments,
        'avg_completion_rate': avg_completion_rate,
        # Feed items
        'recent_users': recent_users,
        'recent_audit_logs': recent_audit_logs,
        'recent_feedback': recent_feedback,
        'unread_feedback_count': unread_feedback_count,
        'recent_attempts': recent_attempts,
        # Tab Lists
        'users_list': users_list,
        'courses_list': courses_list,
        'all_categories': all_categories,
        'labs_list': labs_list,
        'quizzes_list': quizzes_list,
        'all_attempts_list': all_attempts_list,
        'audit_logs_list': audit_logs_list,
        'all_feedback_list': all_feedback_list,
        # Chart JSON
        'course_chart_labels_json': json.dumps(course_chart_labels),
        'course_chart_enrollments_json': json.dumps(course_chart_enrollments),
        'course_chart_completions_json': json.dumps(course_chart_completions),
        'passed_quiz_count': passed_quiz_count,
        'failed_quiz_count': failed_quiz_count,
        'lab_chart_labels_json': json.dumps(lab_chart_labels),
        'lab_chart_completions_json': json.dumps(lab_chart_completions),
    }
    return render(request, 'dashboard/admin_dashboard.html', context)


# ==============================================================================
# USER MANAGEMENT ACTION HANDLERS
# ==============================================================================

@user_passes_test(is_admin, login_url='login')
def admin_toggle_user_status(request, user_id):
    if request.method != 'POST':
        return redirect('/admin-portal/?tab=users')

    target_user = get_object_or_404(User, id=user_id)
    if target_user == request.user:
        messages.error(request, "Security violation: You cannot deactivate your own administrative account.")
        return redirect('/admin-portal/?tab=users')

    target_user.is_active = not target_user.is_active
    target_user.save()

    status_str = "Activated" if target_user.is_active else "Deactivated"
    log_admin_activity(
        request.user,
        f"USER_{status_str.upper()}",
        "User",
        target_user.id,
        f"{status_str} account for {target_user.username} ({target_user.email})",
        request
    )
    messages.success(request, f"User '{target_user.username}' has been successfully {status_str.lower()}.")
    return redirect('/admin-portal/?tab=users')


@user_passes_test(is_admin, login_url='login')
def admin_change_user_role(request, user_id):
    if request.method != 'POST':
        return redirect('/admin-portal/?tab=users')

    target_user = get_object_or_404(User, id=user_id)
    new_role = request.POST.get('role')

    if new_role in [User.ROLE_STUDENT, User.ROLE_ADMIN]:
        old_role = target_user.role
        target_user.role = new_role
        if new_role == User.ROLE_ADMIN:
            target_user.is_staff = True
        else:
            if not target_user.is_superuser:
                target_user.is_staff = False
        target_user.save()

        log_admin_activity(
            request.user,
            "ROLE_CHANGE",
            "User",
            target_user.id,
            f"Changed role of {target_user.username} from {old_role} to {new_role}",
            request
        )
        messages.success(request, f"Role for '{target_user.username}' updated to {new_role}.")
    return redirect('/admin-portal/?tab=users')


@user_passes_test(is_admin, login_url='login')
def admin_user_detail_json(request, user_id):
    target_user = get_object_or_404(User, id=user_id)
    enrollments = list(target_user.enrollments.values('course__title', 'progress', 'enrolled_at'))
    completed_labs = list(target_user.lab_progress.filter(completed=True).values('lab__title', 'score', 'completed_at'))
    quiz_attempts = list(target_user.quiz_attempts.values('quiz__title', 'score', 'passed', 'started_at'))

    return JsonResponse({
        'username': target_user.username,
        'full_name': f"{target_user.first_name} {target_user.last_name}",
        'email': target_user.email,
        'role': target_user.role,
        'university': target_user.university or 'N/A',
        'is_active': target_user.is_active,
        'date_joined': target_user.date_joined.strftime('%Y-%m-%d %H:%M'),
        'last_login': target_user.last_login.strftime('%Y-%m-%d %H:%M') if target_user.last_login else 'Never',
        'enrollments': enrollments,
        'completed_labs': completed_labs,
        'quiz_attempts': quiz_attempts,
    })


# ==============================================================================
# COURSE MANAGEMENT ACTION HANDLERS
# ==============================================================================

@user_passes_test(is_admin, login_url='login')
def admin_create_course(request):
    if request.method != 'POST':
        return redirect('/admin-portal/?tab=courses')

    title = request.POST.get('title', '').strip()
    category_id = request.POST.get('category_id')
    difficulty = request.POST.get('difficulty', Course.DIFFICULTY_BEGINNER)
    description = request.POST.get('description', '').strip()
    short_desc = request.POST.get('short_desc', description[:250]).strip()
    duration_hours = request.POST.get('duration_hours', 10.0)
    is_published = 'is_published' in request.POST

    if not title:
        messages.error(request, "Course title is required.")
        return redirect('/admin-portal/?tab=courses')

    category = get_object_or_404(Category, id=category_id) if category_id else None
    base_slug = slugify(title)
    slug = base_slug
    counter = 1
    while Course.objects.filter(slug=slug).exists():
        slug = f"{base_slug}-{counter}"
        counter += 1

    course = Course.objects.create(
        title=title,
        slug=slug,
        category=category,
        difficulty=difficulty,
        short_desc=short_desc,
        description=description,
        duration_hours=float(duration_hours or 10.0),
        is_published=is_published,
        sort_order=Course.objects.count() + 1
    )

    if course.is_published:
        try:
            from progress.models import Notification
            from django.contrib.auth import get_user_model
            UserModel = get_user_model()
            for s in UserModel.objects.filter(role=UserModel.ROLE_STUDENT)[:50]:
                Notification.objects.get_or_create(
                    user=s,
                    notification_type=Notification.TYPE_COURSE_ANNOUNCEMENT,
                    title=f"New Course: {course.title}",
                    defaults={
                        'message': f"A new cybersecurity course '{course.title}' ({course.get_difficulty_display()}) is now available in the catalog.",
                        'target_url': f"/courses/{course.slug}/"
                    }
                )
        except Exception:
            pass

    log_admin_activity(request.user, "COURSE_CREATE", "Course", course.id, f"Created course '{course.title}'", request)
    messages.success(request, f"Course '{course.title}' created successfully.")
    return redirect('/admin-portal/?tab=courses')


@user_passes_test(is_admin, login_url='login')
def admin_toggle_course_publish(request, course_id):
    if request.method != 'POST':
        return redirect('/admin-portal/?tab=courses')

    course = get_object_or_404(Course, id=course_id)
    course.is_published = not course.is_published
    course.save()

    status_str = "Published" if course.is_published else "Unpublished"
    log_admin_activity(request.user, f"COURSE_{status_str.upper()}", "Course", course.id, f"{status_str} course '{course.title}'", request)
    messages.success(request, f"Course '{course.title}' is now {status_str.lower()}.")
    return redirect('/admin-portal/?tab=courses')


@user_passes_test(is_admin, login_url='login')
def admin_delete_course(request, course_id):
    if request.method != 'POST':
        return redirect('/admin-portal/?tab=courses')

    course = get_object_or_404(Course, id=course_id)
    title = course.title
    course.delete()

    log_admin_activity(request.user, "COURSE_DELETE", "Course", course_id, f"Deleted course '{title}'", request)
    messages.success(request, f"Course '{title}' and related modules were permanently deleted.")
    return redirect('/admin-portal/?tab=courses')


@user_passes_test(is_admin, login_url='login')
def admin_create_category(request):
    if request.method != 'POST':
        return redirect('/admin-portal/?tab=courses')

    name = request.POST.get('name', '').strip()
    if name:
        slug = slugify(name)
        cat, created = Category.objects.get_or_create(slug=slug, defaults={'name': name})
        if created:
            log_admin_activity(request.user, "CATEGORY_CREATE", "Category", cat.id, f"Created category '{name}'", request)
            messages.success(request, f"Category '{name}' created.")
        else:
            messages.info(request, f"Category '{name}' already exists.")
    return redirect('/admin-portal/?tab=courses')


# ==============================================================================
# LAB MANAGEMENT ACTION HANDLERS
# ==============================================================================

@user_passes_test(is_admin, login_url='login')
def admin_create_lab(request):
    if request.method != 'POST':
        return redirect('/admin-portal/?tab=labs')

    title = request.POST.get('title', '').strip()
    category = request.POST.get('category', 'SQL Injection Awareness')
    difficulty = request.POST.get('difficulty', Lab.DIFFICULTY_INTERMEDIATE)
    description = request.POST.get('description', '').strip()
    scenario = request.POST.get('scenario', '').strip()
    instructions = request.POST.get('instructions', '').strip()
    estimated_time = request.POST.get('estimated_time', 25)
    points = request.POST.get('points', 100)
    is_published = 'is_published' in request.POST

    if not title:
        messages.error(request, "Lab title is required.")
        return redirect('/admin-portal/?tab=labs')

    base_slug = slugify(title)
    slug = base_slug
    counter = 1
    while Lab.objects.filter(slug=slug).exists():
        slug = f"{base_slug}-{counter}"
        counter += 1

    lab = Lab.objects.create(
        title=title,
        slug=slug,
        category=category,
        difficulty=difficulty,
        description=description,
        scenario=scenario,
        instructions=instructions,
        estimated_time=int(estimated_time or 25),
        points=int(points or 100),
        is_published=is_published,
        sort_order=Lab.objects.count() + 1
    )

    log_admin_activity(request.user, "LAB_CREATE", "Lab", lab.id, f"Created lab '{lab.title}'", request)
    messages.success(request, f"Lab '{lab.title}' created.")
    return redirect('/admin-portal/?tab=labs')


@user_passes_test(is_admin, login_url='login')
def admin_toggle_lab_publish(request, lab_id):
    if request.method != 'POST':
        return redirect('/admin-portal/?tab=labs')

    lab = get_object_or_404(Lab, id=lab_id)
    lab.is_published = not lab.is_published
    lab.save()

    status_str = "Published" if lab.is_published else "Unpublished"
    log_admin_activity(request.user, f"LAB_{status_str.upper()}", "Lab", lab.id, f"{status_str} lab '{lab.title}'", request)
    messages.success(request, f"Lab '{lab.title}' is now {status_str.lower()}.")
    return redirect('/admin-portal/?tab=labs')


@user_passes_test(is_admin, login_url='login')
def admin_add_lab_task(request, lab_id):
    if request.method != 'POST':
        return redirect('/admin-portal/?tab=labs')

    lab = get_object_or_404(Lab, id=lab_id)
    title = request.POST.get('title', '').strip()
    description = request.POST.get('description', '').strip()
    hint = request.POST.get('hint', '').strip()
    expected_answer = request.POST.get('expected_answer', '').strip()
    points = int(request.POST.get('points', 25))

    next_num = lab.tasks.count() + 1
    task = LabTask.objects.create(
        lab=lab,
        task_number=next_num,
        title=title,
        description=description,
        hint=hint,
        expected_answer=expected_answer,
        points=points
    )

    log_admin_activity(request.user, "LAB_TASK_CREATE", "LabTask", task.id, f"Added Task {next_num} to lab '{lab.title}'", request)
    messages.success(request, f"Task {next_num} added to '{lab.title}'.")
    return redirect('/admin-portal/?tab=labs')


# ==============================================================================
# QUIZ MANAGEMENT ACTION HANDLERS
# ==============================================================================

@user_passes_test(is_admin, login_url='login')
def admin_create_quiz(request):
    if request.method != 'POST':
        return redirect('/admin-portal/?tab=quizzes')

    title = request.POST.get('title', '').strip()
    course_id = request.POST.get('course_id')
    passing_score = int(request.POST.get('passing_score', 70))
    time_limit_mins = int(request.POST.get('time_limit_mins', 15))
    max_attempts = int(request.POST.get('max_attempts', 3))
    description = request.POST.get('description', '').strip()

    course = get_object_or_404(Course, id=course_id)
    quiz = Quiz.objects.create(
        course=course,
        title=title,
        description=description,
        passing_score=passing_score,
        time_limit_mins=time_limit_mins,
        max_attempts=max_attempts
    )

    log_admin_activity(request.user, "QUIZ_CREATE", "Quiz", quiz.id, f"Created assessment '{quiz.title}'", request)
    messages.success(request, f"Quiz '{quiz.title}' created.")
    return redirect('/admin-portal/?tab=quizzes')


@user_passes_test(is_admin, login_url='login')
def admin_add_quiz_question(request, quiz_id):
    if request.method != 'POST':
        return redirect('/admin-portal/?tab=quizzes')

    quiz = get_object_or_404(Quiz, id=quiz_id)
    question_text = request.POST.get('question', '').strip()
    topic = request.POST.get('topic', 'General Security').strip()
    explanation = request.POST.get('explanation', '').strip()
    points = int(request.POST.get('points', 1))

    opt1 = request.POST.get('option_1', '').strip()
    opt2 = request.POST.get('option_2', '').strip()
    opt3 = request.POST.get('option_3', '').strip()
    opt4 = request.POST.get('option_4', '').strip()
    correct_idx = request.POST.get('correct_option', '1')

    if not question_text or not opt1 or not opt2:
        messages.error(request, "Question text and at least 2 options are required.")
        return redirect('/admin-portal/?tab=quizzes')

    q = Question.objects.create(
        quiz=quiz,
        question=question_text,
        topic=topic,
        explanation=explanation,
        points=points,
        sort_order=quiz.questions.count() + 1
    )

    options = [opt1, opt2, opt3, opt4]
    for idx, opt_text in enumerate(options, 1):
        if opt_text:
            AnswerOption.objects.create(
                question=q,
                option_text=opt_text,
                is_correct=(str(idx) == str(correct_idx)),
                sort_order=idx
            )

    log_admin_activity(request.user, "QUIZ_QUESTION_ADD", "Question", q.id, f"Added question to quiz '{quiz.title}'", request)
    messages.success(request, f"Question added to '{quiz.title}'.")
    return redirect('/admin-portal/?tab=quizzes')


@user_passes_test(is_admin, login_url='login')
def admin_toggle_feedback_read(request, feedback_id):
    if request.method != 'POST':
        return redirect('/admin-portal/?tab=feedback')

    fb = get_object_or_404(Feedback, id=feedback_id)
    fb.is_read = not fb.is_read
    fb.save()
    status_str = "read" if fb.is_read else "unread"
    log_admin_activity(request.user, "FEEDBACK_STATUS_CHANGE", "Feedback", fb.id, f"Marked feedback #{fb.id} as {status_str}", request)
    messages.success(request, f"Feedback #{fb.id} marked as {status_str}.")
    return redirect('/admin-portal/?tab=feedback')


@user_passes_test(is_admin, login_url='login')
def admin_delete_feedback(request, feedback_id):
    if request.method != 'POST':
        return redirect('/admin-portal/?tab=feedback')

    fb = get_object_or_404(Feedback, id=feedback_id)
    fb_id = fb.id
    fb.delete()
    log_admin_activity(request.user, "FEEDBACK_DELETE", "Feedback", fb_id, f"Deleted feedback #{fb_id}", request)
    messages.success(request, f"Feedback #{fb_id} deleted.")
    return redirect('/admin-portal/?tab=feedback')

