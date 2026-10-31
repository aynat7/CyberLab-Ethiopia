from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Course, Category, Lesson
from progress.models import Enrollment, LessonProgress


def course_list_view(request):
    category_slug = request.GET.get('category')
    difficulty = request.GET.get('difficulty')
    search_query = request.GET.get('q')

    courses = Course.objects.filter(is_published=True).select_related('category')

    if category_slug:
        courses = courses.filter(category__slug=category_slug)
    if difficulty:
        courses = courses.filter(difficulty=difficulty)
    if search_query:
        courses = courses.filter(title__icontains=search_query)

    categories = Category.objects.all()

    enrolled_course_ids = []
    if request.user.is_authenticated:
        enrolled_course_ids = list(request.user.enrollments.values_list('course_id', flat=True))

    return render(request, 'courses/course_list.html', {
        'courses': courses,
        'categories': categories,
        'selected_category': category_slug,
        'selected_difficulty': difficulty,
        'enrolled_course_ids': enrolled_course_ids,
        'search_query': search_query or '',
    })


def course_detail_view(request, slug):
    course = get_object_or_404(Course.objects.prefetch_related('modules__lessons', 'quizzes'), slug=slug, is_published=True)

    is_enrolled = False
    enrollment = None
    completed_lesson_ids = set()

    if request.user.is_authenticated:
        enrollment = Enrollment.objects.filter(user=request.user, course=course).first()
        is_enrolled = enrollment is not None
        if is_enrolled:
            completed_lesson_ids = set(
                LessonProgress.objects.filter(user=request.user, course=course, completed=True)
                .values_list('lesson_id', flat=True)
            )

    return render(request, 'courses/course_detail.html', {
        'course': course,
        'is_enrolled': is_enrolled,
        'enrollment': enrollment,
        'completed_lesson_ids': completed_lesson_ids,
    })


@login_required
def lesson_view(request, course_slug, lesson_id):
    course = get_object_or_404(Course, slug=course_slug)
    lesson = get_object_or_404(Lesson, id=lesson_id, course=course)

    # Enrollment check
    enrollment, created = Enrollment.objects.get_or_create(user=request.user, course=course)

    # Get lesson progress
    progress_obj, _ = LessonProgress.objects.get_or_create(user=request.user, lesson=lesson, course=course)

    # Fetch all course lessons for sidebar
    all_lessons = list(Lesson.objects.filter(course=course).select_related('module').order_by('module__sort_order', 'sort_order'))

    # Completed IDs
    completed_ids = set(
        LessonProgress.objects.filter(user=request.user, course=course, completed=True).values_list('lesson_id', flat=True)
    )

    # Next & Previous
    current_idx = -1
    for idx, l in enumerate(all_lessons):
        if l.id == lesson.id:
            current_idx = idx
            break

    prev_lesson = all_lessons[current_idx - 1] if current_idx > 0 else None
    next_lesson = all_lessons[current_idx + 1] if current_idx < len(all_lessons) - 1 else None

    return render(request, 'courses/lesson.html', {
        'course': course,
        'lesson': lesson,
        'all_lessons': all_lessons,
        'completed_ids': completed_ids,
        'is_completed': progress_obj.completed,
        'prev_lesson': prev_lesson,
        'next_lesson': next_lesson,
        'enrollment': enrollment,
    })


@login_required
def enroll_course_view(request, slug):
    course = get_object_or_404(Course, slug=slug, is_published=True)
    enrollment, created = Enrollment.objects.get_or_create(user=request.user, course=course)
    if created:
        messages.success(request, f'Successfully enrolled in {course.title}!')
    else:
        messages.info(request, f'You are already enrolled in {course.title}.')
    return redirect('course_detail', slug=slug)
