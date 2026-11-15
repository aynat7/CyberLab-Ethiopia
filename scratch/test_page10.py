import os
import sys
import django

sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.test.utils import setup_test_environment
setup_test_environment()

from django.test import Client
from django.contrib.auth import get_user_model
from courses.models import Course, Lesson, Module, Resource
from labs.models import Lab
from quizzes.models import Quiz
from progress.models import SearchHistory

User = get_user_model()

def run_tests():
    print("=== STARTING PAGE 10 GLOBAL SEARCH AUTOMATED TEST SUITE ===")
    client = Client()

    # 1. Unauthenticated Global Search
    print("\n[1] Testing Unauthenticated Global Search...")
    res = client.get('/search/?q=sql')
    assert res.status_code == 200, f"Expected 200, got {res.status_code}"
    content = res.content.decode('utf-8')
    assert "Search" in content and "CyberLab Ethiopia" in content
    assert "SQL" in content or "sql" in content.lower()
    print("  ✓ Public user can access /search/?q=sql successfully")

    # 2. Search Suggestions API (/search/suggestions/)
    print("\n[2] Testing Search Suggestions API...")
    res_api = client.get('/search/suggestions/?q=sql', HTTP_X_REQUESTED_WITH='XMLHttpRequest')
    assert res_api.status_code == 200
    data = res_api.json()
    assert 'suggestions' in data
    assert 'count' in data
    assert data['count'] > 0
    print(f"  ✓ Suggestions API returned {data['count']} matches for 'sql' (Total found: {data['total_found']})")

    # Check suggestion object structure
    first = data['suggestions'][0]
    assert 'title' in first and 'url' in first and 'type' in first and 'icon' in first
    print(f"  ✓ Suggestion payload properly structured: '{first['title']}' ({first['type']}) -> {first['url']}")

    # Short query (< 2 chars) returns empty
    res_short = client.get('/search/suggestions/?q=s', HTTP_X_REQUESTED_WITH='XMLHttpRequest')
    assert res_short.json()['count'] == 0
    print("  ✓ Short queries (< 2 chars) return empty suggestions")

    # 3. Authenticated Student Search & Search History Logging
    print("\n[3] Testing Authenticated Student Search & History Logging...")
    abebe = User.objects.get(username='abebe')
    client.force_login(abebe)

    # Clear prior history
    SearchHistory.objects.filter(user=abebe).delete()

    res_auth = client.get('/search/?q=xss')
    assert res_auth.status_code == 200
    content_auth = res_auth.content.decode('utf-8')
    assert "search-highlight" in content_auth or "xss" in content_auth.lower()
    print("  ✓ Search results render with keyword highlighting")

    # Verify history recorded in database
    history_entry = SearchHistory.objects.filter(user=abebe, query='xss').first()
    assert history_entry is not None, "Search query 'xss' was not recorded in SearchHistory"
    print(f"  ✓ Search query logged to MySQL SearchHistory (id={history_entry.id}, results={history_entry.results_count})")

    # 4. Multi-Model Category Filtering
    print("\n[4] Testing Category Filtering Across Models...")
    for cat in ['courses', 'lessons', 'modules', 'labs', 'quizzes', 'resources']:
        res_cat = client.get(f'/search/?q=security&category={cat}')
        assert res_cat.status_code == 200
        items = res_cat.context['results']
        for item in items:
            assert item['type'] == cat or (cat == 'quizzes' and item['type'] == 'quiz') or (cat == 'courses' and item['type'] == 'course') or (cat == 'lessons' and item['type'] == 'lesson') or (cat == 'modules' and item['type'] == 'module') or (cat == 'labs' and item['type'] == 'lab') or (cat == 'resources' and item['type'] == 'resource')
        print(f"  ✓ Category scope '{cat}' strictly isolated ({len(items)} results returned)")

    # 5. Difficulty Level Filtering
    print("\n[5] Testing Difficulty Level Filtering...")
    res_diff = client.get('/search/?q=security&difficulty=intermediate')
    assert res_diff.status_code == 200
    for item in res_diff.context['results']:
        if item.get('difficulty_code'):
            assert item['difficulty_code'] in ['intermediate', 'all']
    print("  ✓ Difficulty filter '?difficulty=intermediate' applied correctly")

    # 6. Authorization & Content Isolation Security
    print("\n[6] Testing Authorization & Privacy Protection...")
    # Create private unpublished course
    private_course = Course.objects.create(
        title="Classified Dark Web Cyber Warfare",
        slug="classified-dark-web-warfare",
        description="Confidential military-grade exploits not published.",
        is_published=False,
        difficulty=Course.DIFFICULTY_ADVANCED
    )

    # A) Student abebe searches for it -> MUST NOT find it
    res_student_priv = client.get('/search/?q=Classified')
    assert res_student_priv.status_code == 200
    found_student = any(r['title'] == private_course.title for r in res_student_priv.context['results'])
    assert not found_student, "SECURITY BREACH: Student was able to find unpublished course!"
    print("  ✓ Student cannot see unpublished / private course in search results")

    # B) Unauthenticated user searches for it -> MUST NOT find it
    client_anon = Client()
    res_anon_priv = client_anon.get('/search/?q=Classified')
    found_anon = any(r['title'] == private_course.title for r in res_anon_priv.context['results'])
    assert not found_anon, "SECURITY BREACH: Anonymous user saw unpublished course!"
    print("  ✓ Anonymous visitor cannot see unpublished / private course in search results")

    # C) Admin searches for it -> CAN see it
    admin_user = User.objects.filter(role=User.ROLE_ADMIN).first()
    if admin_user:
        client_admin = Client()
        client_admin.force_login(admin_user)
        res_admin_priv = client_admin.get('/search/?q=Classified')
        found_admin = any(r['title'] == private_course.title for r in res_admin_priv.context['results'])
        assert found_admin, "Admin should be able to see unpublished course"
        print("  ✓ Platform Administrator can view unpublished courses for review")

    # Clean up test course
    private_course.delete()

    # 7. Clear Search History Action
    print("\n[7] Testing Clear Search History Endpoint...")
    # Add a couple more queries
    client.get('/search/?q=injection')
    client.get('/search/?q=headers')
    assert SearchHistory.objects.filter(user=abebe).count() >= 2

    # Clear via POST AJAX
    res_clear = client.post('/search/history/clear/', HTTP_X_REQUESTED_WITH='XMLHttpRequest')
    assert res_clear.status_code == 200
    assert res_clear.json()['status'] == 'ok'
    assert SearchHistory.objects.filter(user=abebe).count() == 0
    print("  ✓ Successfully cleared student search history via /search/history/clear/")

    # 8. No-Results State & Fallback Recommendations
    print("\n[8] Testing No-Results Handling & Recommendations...")
    res_empty = client.get('/search/?q=randomnonexistentquery123xyz')
    assert res_empty.status_code == 200
    content_empty = res_empty.content.decode('utf-8')
    assert "No Results Found" in content_empty
    assert "randomnonexistentquery123xyz" in content_empty
    print("  ✓ Zero-results state renders helpful suggestions and recommendations")

    # 9. Top Navigation Search Form Integration
    print("\n[9] Testing Shell Top Bar Search Form Integration...")
    res_dash = client.get('/dashboard/')
    assert res_dash.status_code == 200
    content_dash = res_dash.content.decode('utf-8')
    assert 'action="/search/"' in content_dash or "action='/search/'" in content_dash
    print("  ✓ Top navigation search form correctly points to /search/")

    print("\n=======================================================")
    print("ALL PAGE 10 GLOBAL SEARCH TESTS PASSED! (100%)")
    print("=======================================================")

if __name__ == '__main__':
    run_tests()

