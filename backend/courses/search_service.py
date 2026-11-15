import re
from django.db.models import Q
from django.utils.html import escape
from django.utils.safestring import mark_safe

from courses.models import Course, Module, Lesson, Resource
from labs.models import Lab
from quizzes.models import Quiz


def highlight_matches(text, query, max_len=220):
    """
    Safely highlights words matching the query inside the text.
    Escapes HTML first, extracts relevant window if long, and wraps matches in <mark>.
    """
    if not text:
        return ""
    
    # Clean text of existing raw html tags for safe preview
    clean_text = re.sub(r'<[^>]+>', ' ', str(text))
    clean_text = re.sub(r'\s+', ' ', clean_text).strip()

    if not query:
        return escape(clean_text[:max_len] + ('...' if len(clean_text) > max_len else ''))

    words = [re.escape(w) for w in query.strip().split() if len(w) > 1]
    if not words:
        return escape(clean_text[:max_len] + ('...' if len(clean_text) > max_len else ''))

    pattern = re.compile(r'(' + '|'.join(words) + r')', re.IGNORECASE)

    # Find first match position to center snippet window
    match = pattern.search(clean_text)
    if match and len(clean_text) > max_len:
        start = max(0, match.start() - 60)
        end = min(len(clean_text), start + max_len)
        snippet = clean_text[start:end]
        if start > 0:
            snippet = '...' + snippet
        if end < len(clean_text):
            snippet = snippet + '...'
    else:
        snippet = clean_text[:max_len] + ('...' if len(clean_text) > max_len else '')

    escaped_snippet = escape(snippet)
    highlighted = pattern.sub(r'<mark class="search-highlight">\1</mark>', escaped_snippet)
    return mark_safe(highlighted)


def execute_global_search(query, category='all', difficulty='all', user=None):
    """
    Executes a multi-model search across Courses, Lessons, Modules, Labs, Quizzes, and Resources.
    Applies strict user authorization rules:
      - Non-staff/students cannot see unpublished content.
    Returns:
      {
        'results': list of result dicts,
        'counts': dict of counts per category,
        'total_count': total matching items across all categories
      }
    """
    query = (query or '').strip()
    is_staff = user and user.is_authenticated and (user.is_staff or getattr(user, 'is_platform_admin', False))

    results = []
    counts = {
        'all': 0,
        'courses': 0,
        'lessons': 0,
        'modules': 0,
        'labs': 0,
        'quizzes': 0,
        'resources': 0,
    }

    if not query:
        return {'results': [], 'counts': counts, 'total_count': 0}

    # 1. COURSES
    courses_qs = Course.objects.all()
    if not is_staff:
        courses_qs = courses_qs.filter(is_published=True)
    if difficulty in ['beginner', 'intermediate', 'advanced']:
        courses_qs = courses_qs.filter(difficulty=difficulty)

    courses_qs = courses_qs.filter(
        Q(title__icontains=query) |
        Q(description__icontains=query) |
        Q(short_desc__icontains=query) |
        Q(category__name__icontains=query)
    ).select_related('category').distinct()

    for c in courses_qs:
        results.append({
            'id': f"course-{c.id}",
            'type': 'course',
            'type_label': 'Course',
            'title': c.title,
            'title_highlighted': highlight_matches(c.title, query, max_len=100),
            'description': c.short_desc or c.description[:180],
            'description_highlighted': highlight_matches(c.short_desc or c.description, query),
            'url': f"/courses/{c.slug}/",
            'category': c.category.name if c.category else 'Cybersecurity',
            'difficulty': c.get_difficulty_display(),
            'difficulty_code': c.difficulty,
            'meta': f"{c.duration_hours or 6} Hours • {c.total_lessons} Lessons",
            'icon': 'bi-journal-code',
            'badge_color': '#06B6D4',
            'action_label': 'Explore Course',
        })
    counts['courses'] = courses_qs.count()

    # 2. LESSONS
    lessons_qs = Lesson.objects.all()
    if not is_staff:
        lessons_qs = lessons_qs.filter(course__is_published=True)
    if difficulty in ['beginner', 'intermediate', 'advanced']:
        lessons_qs = lessons_qs.filter(course__difficulty=difficulty)

    lessons_qs = lessons_qs.filter(
        Q(title__icontains=query) |
        Q(content__icontains=query) |
        Q(course__title__icontains=query) |
        Q(module__title__icontains=query)
    ).select_related('course', 'module').distinct()

    for l in lessons_qs:
        results.append({
            'id': f"lesson-{l.id}",
            'type': 'lesson',
            'type_label': 'Lesson',
            'title': l.title,
            'title_highlighted': highlight_matches(l.title, query, max_len=100),
            'description': l.content[:200],
            'description_highlighted': highlight_matches(l.content, query),
            'url': f"/courses/{l.course.slug}/lessons/{l.id}/",
            'category': l.course.title,
            'difficulty': l.course.get_difficulty_display(),
            'difficulty_code': l.course.difficulty,
            'meta': f"{l.duration_mins} mins • {l.module.title}",
            'icon': 'bi-file-earmark-code',
            'badge_color': '#10B981',
            'action_label': 'Open Lesson',
        })
    counts['lessons'] = lessons_qs.count()

    # 3. MODULES
    modules_qs = Module.objects.all()
    if not is_staff:
        modules_qs = modules_qs.filter(course__is_published=True)
    if difficulty in ['beginner', 'intermediate', 'advanced']:
        modules_qs = modules_qs.filter(course__difficulty=difficulty)

    modules_qs = modules_qs.filter(
        Q(title__icontains=query) |
        Q(description__icontains=query) |
        Q(course__title__icontains=query)
    ).select_related('course').distinct()

    for m in modules_qs:
        results.append({
            'id': f"module-{m.id}",
            'type': 'module',
            'type_label': 'Module',
            'title': m.title,
            'title_highlighted': highlight_matches(m.title, query, max_len=100),
            'description': m.description or f"Curriculum module of {m.course.title}",
            'description_highlighted': highlight_matches(m.description or m.course.title, query),
            'url': f"/courses/{m.course.slug}/",
            'category': m.course.title,
            'difficulty': m.course.get_difficulty_display(),
            'difficulty_code': m.course.difficulty,
            'meta': f"{m.lessons.count()} Lessons included",
            'icon': 'bi-folder2-open',
            'badge_color': '#38BDF8',
            'action_label': 'View in Curriculum',
        })
    counts['modules'] = modules_qs.count()

    # 4. PRACTICAL LABS
    labs_qs = Lab.objects.all()
    if not is_staff:
        labs_qs = labs_qs.filter(is_published=True)
    if difficulty in ['beginner', 'intermediate', 'advanced']:
        labs_qs = labs_qs.filter(difficulty=difficulty)

    labs_qs = labs_qs.filter(
        Q(title__icontains=query) |
        Q(description__icontains=query) |
        Q(scenario__icontains=query) |
        Q(category__icontains=query) |
        Q(objectives__icontains=query)
    ).distinct()

    for lab in labs_qs:
        results.append({
            'id': f"lab-{lab.id}",
            'type': 'lab',
            'type_label': 'Practical Lab',
            'title': lab.title,
            'title_highlighted': highlight_matches(lab.title, query, max_len=100),
            'description': lab.description or lab.scenario[:180],
            'description_highlighted': highlight_matches(lab.description or lab.scenario, query),
            'url': f"/labs/{lab.slug}/workspace/",
            'category': lab.category,
            'difficulty': lab.get_difficulty_display(),
            'difficulty_code': lab.difficulty,
            'meta': f"{lab.points} Points • {lab.estimated_time} mins • {lab.lab_type.title()}",
            'icon': 'bi-cpu',
            'badge_color': '#F59E0B',
            'action_label': 'Launch Lab Workspace',
        })
    counts['labs'] = labs_qs.count()

    # 5. QUIZZES
    quizzes_qs = Quiz.objects.all()
    if not is_staff:
        quizzes_qs = quizzes_qs.filter(course__is_published=True)
    if difficulty in ['beginner', 'intermediate', 'advanced']:
        quizzes_qs = quizzes_qs.filter(course__difficulty=difficulty)

    quizzes_qs = quizzes_qs.filter(
        Q(title__icontains=query) |
        Q(description__icontains=query) |
        Q(course__title__icontains=query)
    ).select_related('course').distinct()

    for q in quizzes_qs:
        results.append({
            'id': f"quiz-{q.id}",
            'type': 'quiz',
            'type_label': 'Assessment',
            'title': q.title,
            'title_highlighted': highlight_matches(q.title, query, max_len=100),
            'description': q.description or f"Assessment quiz with {q.total_questions} questions for {q.course.title}",
            'description_highlighted': highlight_matches(q.description or q.course.title, query),
            'url': f"/quizzes/{q.id}/",
            'category': q.course.title,
            'difficulty': q.course.get_difficulty_display(),
            'difficulty_code': q.course.difficulty,
            'meta': f"{q.total_questions} Questions • Pass mark {q.passing_score}%",
            'icon': 'bi-patch-question',
            'badge_color': '#8B5CF6',
            'action_label': 'Take Quiz',
        })
    counts['quizzes'] = quizzes_qs.count()

    # 6. LEARNING RESOURCES
    resources_qs = Resource.objects.all()
    if not is_staff:
        resources_qs = resources_qs.filter(is_published=True)

    resources_qs = resources_qs.filter(
        Q(title__icontains=query) |
        Q(description__icontains=query) |
        Q(category__icontains=query) |
        Q(resource_type__icontains=query)
    ).distinct()

    for r in resources_qs:
        results.append({
            'id': f"resource-{r.id}",
            'type': 'resource',
            'type_label': r.get_resource_type_display(),
            'title': r.title,
            'title_highlighted': highlight_matches(r.title, query, max_len=100),
            'description': r.description,
            'description_highlighted': highlight_matches(r.description, query),
            'url': r.url,
            'category': r.category,
            'difficulty': 'Reference',
            'difficulty_code': 'intermediate',
            'meta': f"{r.get_resource_type_display()} • {'External' if r.is_external else 'CyberLab Internal'}",
            'icon': 'bi-bookmark-star',
            'badge_color': '#EC4899',
            'action_label': 'Open Reference',
            'is_external': r.is_external,
        })
    counts['resources'] = resources_qs.count()

    # Total Count across all categories
    counts['all'] = sum(counts[k] for k in counts if k != 'all')

    # Category Filtering
    if category and category != 'all':
        filtered_results = [item for item in results if item['type'] == category]
    else:
        filtered_results = results

    return {
        'results': filtered_results,
        'counts': counts,
        'total_count': counts['all'],
    }

