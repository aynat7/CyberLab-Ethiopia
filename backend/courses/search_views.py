from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.utils import timezone
from django.contrib import messages

from courses.search_service import execute_global_search
from courses.models import Course, Resource
from labs.models import Lab
from progress.models import SearchHistory


POPULAR_SEARCHES = [
    "SQL Injection",
    "Cross-Site Scripting (XSS)",
    "OWASP Top 10",
    "Linux Security",
    "Network Security",
    "IDOR",
    "Authentication",
    "HTTP Headers",
]


def global_search_view(request):
    """
    Primary Global Search View for CyberLab Ethiopia.
    Searches across Courses, Lessons, Modules, Labs, Quizzes, and Resources.
    """
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', 'all').strip()
    difficulty = request.GET.get('difficulty', 'all').strip()

    # Execute search with permission isolation
    search_data = execute_global_search(
        query=query,
        category=category,
        difficulty=difficulty,
        user=request.user
    )

    results = search_data['results']
    counts = search_data['counts']
    total_count = search_data['total_count']

    # Retrieve and record search history
    recent_searches = []
    if request.user.is_authenticated:
        recent_searches = list(
            SearchHistory.objects.filter(user=request.user)
            .values_list('query', flat=True)
            .distinct()[:8]
        )

        if query:
            # Record query if not identical to the most recent search
            last = SearchHistory.objects.filter(user=request.user).first()
            if not last or last.query.lower() != query.lower():
                SearchHistory.objects.create(
                    user=request.user,
                    query=query,
                    category=category,
                    results_count=total_count
                )

    # Recommendations for empty query or zero results
    recommended_courses = Course.objects.filter(is_published=True)[:3]
    recommended_labs = Lab.objects.filter(is_published=True)[:3]

    return render(request, 'pages/global_search.html', {
        'query': query,
        'category': category,
        'difficulty': difficulty,
        'results': results,
        'counts': counts,
        'total_count': total_count,
        'recent_searches': recent_searches,
        'popular_searches': POPULAR_SEARCHES,
        'recommended_courses': recommended_courses,
        'recommended_labs': recommended_labs,
    })


def search_suggestions_api(request):
    """
    Instant auto-complete suggestions endpoint (for live typing dropdowns).
    Returns debounced search suggestions across all authorized content.
    """
    query = request.GET.get('q', '').strip()
    if len(query) < 2:
        return JsonResponse({'query': query, 'suggestions': [], 'count': 0})

    search_data = execute_global_search(
        query=query,
        category='all',
        difficulty='all',
        user=request.user
    )

    # Return top 8 concise suggestions
    raw_results = search_data['results'][:8]
    suggestions = []
    for item in raw_results:
        suggestions.append({
            'id': item['id'],
            'title': item['title'],
            'type': item['type_label'],
            'type_code': item['type'],
            'category': item['category'],
            'difficulty': item['difficulty'],
            'url': item['url'],
            'icon': item['icon'],
            'badge_color': item['badge_color'],
        })

    return JsonResponse({
        'query': query,
        'suggestions': suggestions,
        'count': len(suggestions),
        'total_found': search_data['total_count']
    })


@login_required
@require_POST
def clear_search_history_view(request):
    """
    Clears all search history records for the current authenticated student.
    """
    deleted_count, _ = SearchHistory.objects.filter(user=request.user).delete()

    if request.headers.get('x-requested-with') == 'XMLHttpRequest' or request.content_type == 'application/json':
        return JsonResponse({'status': 'ok', 'cleared_count': deleted_count})

    messages.success(request, 'Search history cleared.')
    return redirect('global_search')

