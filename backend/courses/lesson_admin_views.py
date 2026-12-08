import re
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import user_passes_test
from django.contrib import messages
from django.http import JsonResponse
from django.utils.text import slugify

from courses.models import Course, Module, Lesson, Category
from quizzes.models import Quiz
from labs.models import Lab
from progress.models import AuditLog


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


def sanitize_html(html_content):
    """
    Sanitizes educational lesson HTML content to prevent stored XSS attacks.
    Strips dangerous <script> tags, inline event handlers (onerror, onload, onclick, etc.),
    and javascript: URI schemes.
    """
    if not html_content:
        return ""
    # Strip script tags and anything inside them
    cleaned = re.sub(r'<script\b[^<]*(?:(?!<\/script>)<[^<]*)*<\/script>', '', html_content, flags=re.IGNORECASE)
    # Strip inline event handlers
    cleaned = re.sub(r'\s+on[a-zA-Z]+\s*=\s*(?:"[^"]*"|\'[^\']*\'|[^\s>]+)', '', cleaned, flags=re.IGNORECASE)
    # Strip javascript: URIs in href and src
    cleaned = re.sub(r'(href|src)\s*=\s*(?:"javascript:[^"]*"|\'javascript:[^\']*\'|javascript:[^\s>]+)', r'\1="#"', cleaned, flags=re.IGNORECASE)
    # Strip data: URIs unless they are images
    cleaned = re.sub(r'(href|src)\s*=\s*(?:"data:(?!image\/)[^"]*"|\'data:(?!image\/)[^\']*\'|data:[^\s>]+)', r'\1="#"', cleaned, flags=re.IGNORECASE)
    return cleaned


# ==============================================================================
# 1. COURSE CURRICULUM MANAGEMENT (Course -> Modules -> Lessons)
# ==============================================================================

@user_passes_test(is_admin, login_url='login')
def admin_course_curriculum_view(request, course_id):
    """
    Shows the complete syllabus hierarchy for a course:
    Course Overview -> Modules -> Lessons with ordering, publication toggles,
    and direct actions to add/edit/delete modules and lessons.
    """
    course = get_object_or_404(Course.objects.select_related('category', 'created_by'), id=course_id)
    modules_qs = course.modules.prefetch_related('lessons__attached_quiz', 'lessons__attached_lab').order_by('sort_order', 'id')

    modules_data = []
    for mod in modules_qs:
        lessons = list(mod.lessons.order_by('sort_order', 'id'))
        modules_data.append({
            'module': mod,
            'lessons': lessons,
            'lesson_count': len(lessons),
            'published_count': sum(1 for l in lessons if l.is_published),
            'total_duration': sum(l.duration_mins for l in lessons),
        })

    all_quizzes = Quiz.objects.filter(course=course).order_by('title')
    all_labs = Lab.objects.all().order_by('title')

    context = {
        'course': course,
        'modules_data': modules_data,
        'total_modules': len(modules_data),
        'total_lessons': sum(m['lesson_count'] for m in modules_data),
        'all_quizzes': all_quizzes,
        'all_labs': all_labs,
    }
    return render(request, 'dashboard/admin_course_curriculum.html', context)


# ==============================================================================
# 2. MODULE CRUD AND REORDERING
# ==============================================================================

@user_passes_test(is_admin, login_url='login')
def admin_create_module_view(request, course_id):
    course = get_object_or_404(Course, id=course_id)
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        is_published = 'is_published' in request.POST

        if not title:
            messages.error(request, "Module title is required.")
            return redirect('admin_course_curriculum', course_id=course.id)

        next_order = course.modules.count() + 1
        module = Module.objects.create(
            course=course,
            title=title,
            description=description,
            sort_order=next_order,
            is_published=is_published
        )
        log_admin_activity(request.user, "MODULE_CREATE", "Module", module.id, f"Created module '{module.title}' in course '{course.title}'", request)
        messages.success(request, f"Module '{module.title}' added to course.")
    return redirect('admin_course_curriculum', course_id=course.id)


@user_passes_test(is_admin, login_url='login')
def admin_edit_module_view(request, module_id):
    module = get_object_or_404(Module, id=module_id)
    course_id = module.course_id
    if request.method == 'POST':
        title = request.POST.get('title', '').strip()
        description = request.POST.get('description', '').strip()
        is_published = 'is_published' in request.POST

        if not title:
            messages.error(request, "Module title cannot be blank.")
            return redirect('admin_course_curriculum', course_id=course_id)

        module.title = title
        module.description = description
        module.is_published = is_published
        module.save()

        log_admin_activity(request.user, "MODULE_UPDATE", "Module", module.id, f"Updated module '{module.title}'", request)
        messages.success(request, f"Module '{module.title}' updated successfully.")
    return redirect('admin_course_curriculum', course_id=course_id)


@user_passes_test(is_admin, login_url='login')
def admin_delete_module_view(request, module_id):
    module = get_object_or_404(Module, id=module_id)
    course_id = module.course_id
    title = module.title
    if request.method == 'POST':
        module.delete()
        log_admin_activity(request.user, "MODULE_DELETE", "Module", module_id, f"Deleted module '{title}' and its lessons", request)
        messages.success(request, f"Module '{title}' and all its lessons were deleted.")
    return redirect('admin_course_curriculum', course_id=course_id)


@user_passes_test(is_admin, login_url='login')
def admin_reorder_module_view(request, module_id, direction):
    module = get_object_or_404(Module, id=module_id)
    course = module.course
    modules = list(course.modules.order_by('sort_order', 'id'))

    try:
        idx = modules.index(module)
        if direction == 'up' and idx > 0:
            swap_module = modules[idx - 1]
            module.sort_order, swap_module.sort_order = swap_module.sort_order, module.sort_order
            module.save()
            swap_module.save()
            messages.success(request, f"Moved module '{module.title}' up.")
        elif direction == 'down' and idx < len(modules) - 1:
            swap_module = modules[idx + 1]
            module.sort_order, swap_module.sort_order = swap_module.sort_order, module.sort_order
            module.save()
            swap_module.save()
            messages.success(request, f"Moved module '{module.title}' down.")
    except Exception as e:
        messages.error(request, f"Failed to reorder: {e}")

    return redirect('admin_course_curriculum', course_id=course.id)


# ==============================================================================
# 3. DEDICATED ADMIN LESSON EDITOR (Create & Edit with Rich Sections)
# ==============================================================================

@user_passes_test(is_admin, login_url='login')
def admin_lesson_editor_view(request, lesson_id=None, course_id=None):
    """
    Dedicated Professional Admin Lesson Editor:
    Supports Lesson Title, Short Description, Course & Module selection,
    Learning Objectives, Rich HTML Content, Featured Image, Video URL (YouTube/Vimeo),
    Duration, Difficulty, Position, Publication Status, and 9 Organized Educational Sections.
    Also supports attaching Quizzes and Practical Labs directly.
    """
    lesson = None
    course = None
    module = None

    if lesson_id:
        lesson = get_object_or_404(Lesson.objects.select_related('course', 'module'), id=lesson_id)
        course = lesson.course
        module = lesson.module
    elif course_id:
        course = get_object_or_404(Course, id=course_id)
        module_id = request.GET.get('module_id')
        if module_id:
            module = Module.objects.filter(id=module_id, course=course).first()
        if not module:
            module = course.modules.order_by('sort_order', 'id').first()

    all_courses = Course.objects.all().order_by('title')
    course_modules = course.modules.order_by('sort_order', 'id') if course else Module.objects.none()
    all_quizzes = Quiz.objects.filter(course=course) if course else Quiz.objects.all()
    all_labs = Lab.objects.all().order_by('title')

    if request.method == 'POST':
        # Retrieve Form Data
        title = request.POST.get('title', '').strip()
        target_course_id = request.POST.get('course_id') or (course.id if course else None)
        target_module_id = request.POST.get('module_id')
        short_desc = request.POST.get('short_desc', '').strip()
        difficulty = request.POST.get('difficulty', Course.DIFFICULTY_BEGINNER)
        lesson_type = request.POST.get('type', Lesson.TYPE_TEXT)
        duration_mins = int(request.POST.get('duration_mins', 20) or 20)
        sort_order = int(request.POST.get('sort_order', 1) or 1)
        is_published = 'is_published' in request.POST
        video_url = request.POST.get('video_url', '').strip()

        # Content & Structured Sections
        raw_content = request.POST.get('content', '').strip()
        learning_objectives = request.POST.get('learning_objectives', '').strip()
        section_intro = request.POST.get('section_intro', '').strip()
        section_explanation = request.POST.get('section_explanation', '').strip()
        section_examples = request.POST.get('section_examples', '').strip()
        section_demonstration = request.POST.get('section_demonstration', '').strip()
        section_common_mistakes = request.POST.get('section_common_mistakes', '').strip()
        section_best_practices = request.POST.get('section_best_practices', '').strip()
        section_summary = request.POST.get('section_summary', '').strip()
        section_further_reading = request.POST.get('section_further_reading', '').strip()

        # Attached Activities
        attached_quiz_id = request.POST.get('attached_quiz_id')
        attached_lab_id = request.POST.get('attached_lab_id')

        # Validation
        if not title:
            messages.error(request, "Lesson title is required.")
            return render(request, 'dashboard/admin_lesson_editor.html', {
                'lesson': lesson, 'course': course, 'module': module,
                'all_courses': all_courses, 'course_modules': course_modules,
                'all_quizzes': all_quizzes, 'all_labs': all_labs,
            })

        target_course = get_object_or_404(Course, id=target_course_id)
        target_module = get_object_or_404(Module, id=target_module_id, course=target_course)

        # Sanitize HTML contents to prevent XSS
        sanitized_content = sanitize_html(raw_content)
        sanitized_intro = sanitize_html(section_intro)
        sanitized_explanation = sanitize_html(section_explanation)
        sanitized_examples = sanitize_html(section_examples)
        sanitized_demonstration = sanitize_html(section_demonstration)
        sanitized_common_mistakes = sanitize_html(section_common_mistakes)
        sanitized_best_practices = sanitize_html(section_best_practices)
        sanitized_summary = sanitize_html(section_summary)
        sanitized_further_reading = sanitize_html(section_further_reading)

        # Fallback content if empty: generate clean preview from structured sections
        if not sanitized_content:
            parts = []
            if sanitized_intro:
                parts.append(f"<div class='lesson-intro mb-4'><h3>Introduction</h3>{sanitized_intro}</div>")
            if sanitized_explanation:
                parts.append(f"<div class='lesson-explanation mb-4'><h3>Technical Explanation</h3>{sanitized_explanation}</div>")
            if sanitized_examples:
                parts.append(f"<div class='lesson-examples mb-4'><h3>Practical Examples</h3>{sanitized_examples}</div>")
            sanitized_content = "\n".join(parts) or "<p>Lesson content coming soon.</p>"

        # Resolve Attached Quiz & Lab
        attached_quiz = Quiz.objects.filter(id=attached_quiz_id).first() if attached_quiz_id else None
        attached_lab = Lab.objects.filter(id=attached_lab_id).first() if attached_lab_id else None

        if lesson:
            # Update Existing
            lesson.title = title
            lesson.course = target_course
            lesson.module = target_module
            lesson.short_desc = short_desc
            lesson.difficulty = difficulty
            lesson.type = lesson_type
            lesson.duration_mins = duration_mins
            lesson.sort_order = sort_order
            lesson.is_published = is_published
            lesson.video_url = video_url
            lesson.content = sanitized_content
            lesson.learning_objectives = learning_objectives
            lesson.section_intro = sanitized_intro
            lesson.section_explanation = sanitized_explanation
            lesson.section_examples = sanitized_examples
            lesson.section_demonstration = sanitized_demonstration
            lesson.section_common_mistakes = sanitized_common_mistakes
            lesson.section_best_practices = sanitized_best_practices
            lesson.section_summary = sanitized_summary
            lesson.section_further_reading = sanitized_further_reading
            lesson.attached_quiz = attached_quiz
            lesson.attached_lab = attached_lab

            if 'featured_image' in request.FILES:
                lesson.featured_image = request.FILES['featured_image']

            lesson.save()
            log_admin_activity(request.user, "LESSON_UPDATE", "Lesson", lesson.id, f"Updated lesson '{lesson.title}'", request)
            messages.success(request, f"Lesson '{lesson.title}' updated successfully.")
        else:
            # Create New
            next_order = target_module.lessons.count() + 1 if not sort_order else sort_order
            lesson = Lesson.objects.create(
                title=title,
                course=target_course,
                module=target_module,
                short_desc=short_desc,
                difficulty=difficulty,
                type=lesson_type,
                duration_mins=duration_mins,
                sort_order=next_order,
                is_published=is_published,
                video_url=video_url,
                content=sanitized_content,
                learning_objectives=learning_objectives,
                section_intro=sanitized_intro,
                section_explanation=sanitized_explanation,
                section_examples=sanitized_examples,
                section_demonstration=sanitized_demonstration,
                section_common_mistakes=sanitized_common_mistakes,
                section_best_practices=sanitized_best_practices,
                section_summary=sanitized_summary,
                section_further_reading=sanitized_further_reading,
                attached_quiz=attached_quiz,
                attached_lab=attached_lab,
            )
            if 'featured_image' in request.FILES:
                lesson.featured_image = request.FILES['featured_image']
                lesson.save()

            log_admin_activity(request.user, "LESSON_CREATE", "Lesson", lesson.id, f"Created lesson '{lesson.title}' in module '{target_module.title}'", request)
            messages.success(request, f"Lesson '{lesson.title}' created successfully.")

        if 'save_and_continue' in request.POST:
            return redirect('admin_edit_lesson', lesson_id=lesson.id)
        return redirect('admin_course_curriculum', course_id=target_course.id)

    context = {
        'lesson': lesson,
        'course': course,
        'module': module,
        'all_courses': all_courses,
        'course_modules': course_modules,
        'all_quizzes': all_quizzes,
        'all_labs': all_labs,
    }
    return render(request, 'dashboard/admin_lesson_editor.html', context)


# ==============================================================================
# 4. LESSON QUICK ACTIONS (Delete, Publish Toggle, Reorder)
# ==============================================================================

@user_passes_test(is_admin, login_url='login')
def admin_delete_lesson_view(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    course_id = lesson.course_id
    title = lesson.title
    if request.method == 'POST':
        lesson.delete()
        log_admin_activity(request.user, "LESSON_DELETE", "Lesson", lesson_id, f"Deleted lesson '{title}'", request)
        messages.success(request, f"Lesson '{title}' deleted permanently.")
    return redirect('admin_course_curriculum', course_id=course_id)


@user_passes_test(is_admin, login_url='login')
def admin_toggle_lesson_publish_view(request, lesson_id):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    course_id = lesson.course_id
    if request.method == 'POST':
        lesson.is_published = not lesson.is_published
        lesson.save()
        status_str = "Published" if lesson.is_published else "Unpublished (Draft)"
        log_admin_activity(request.user, f"LESSON_{'PUBLISH' if lesson.is_published else 'UNPUBLISH'}", "Lesson", lesson.id, f"{status_str} lesson '{lesson.title}'", request)
        messages.success(request, f"Lesson '{lesson.title}' is now {status_str.lower()}.")
    return redirect('admin_course_curriculum', course_id=course_id)


@user_passes_test(is_admin, login_url='login')
def admin_reorder_lesson_view(request, lesson_id, direction):
    lesson = get_object_or_404(Lesson, id=lesson_id)
    module = lesson.module
    course_id = lesson.course_id
    lessons = list(module.lessons.order_by('sort_order', 'id'))

    try:
        idx = lessons.index(lesson)
        if direction == 'up' and idx > 0:
            swap_lesson = lessons[idx - 1]
            lesson.sort_order, swap_lesson.sort_order = swap_lesson.sort_order, lesson.sort_order
            lesson.save()
            swap_lesson.save()
            messages.success(request, f"Moved '{lesson.title}' up.")
        elif direction == 'down' and idx < len(lessons) - 1:
            swap_lesson = lessons[idx + 1]
            lesson.sort_order, swap_lesson.sort_order = swap_lesson.sort_order, lesson.sort_order
            lesson.save()
            swap_lesson.save()
            messages.success(request, f"Moved '{lesson.title}' down.")
    except Exception as e:
        messages.error(request, f"Could not reorder: {e}")

    return redirect('admin_course_curriculum', course_id=course_id)
