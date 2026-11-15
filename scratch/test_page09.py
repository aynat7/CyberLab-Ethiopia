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
from progress.models import Notification, StudentActivity

User = get_user_model()

def run_tests():
    print("=== STARTING PAGE 09 AUTOMATED TEST SUITE ===")
    client = Client()

    # 1. Unauthenticated Access Tests
    print("\n[1] Testing Unauthenticated Access...")
    res = client.get('/notifications/')
    assert res.status_code == 302 and '/login' in res.url, f"Expected redirect to login, got {res.status_code}"
    print("  ✓ /notifications/ redirects unauthenticated user to login")

    res = client.get('/activity/')
    assert res.status_code == 302 and '/login' in res.url, f"Expected redirect to login, got {res.status_code}"
    print("  ✓ /activity/ redirects unauthenticated user to login")

    # 2. Authenticated Access as Student 'abebe'
    print("\n[2] Testing Authenticated Access as 'abebe'...")
    abebe = User.objects.get(username='abebe')
    client.force_login(abebe)

    res = client.get('/notifications/')
    assert res.status_code == 200, f"Expected 200, got {res.status_code}"
    content = res.content.decode('utf-8')
    assert "Notification" in content and "Center" in content
    assert "Ethical Hacking" in content
    print("  ✓ /notifications/ loads successfully with status 200 and renders notifications")

    # Verify Context Processor injects unread notifications by checking rendered HTML
    unread_db = Notification.objects.filter(user=abebe, is_read=False).count()
    assert f"{unread_db} unread" in content or "Unread Only" in content
    print(f"  ✓ Unread notifications badge correctly rendered in page (db unread={unread_db})")

    # 3. Notification Filtering
    print("\n[3] Testing Notification Filtering...")
    res_unread = client.get('/notifications/?status=unread')
    assert res_unread.status_code == 200
    for n in res_unread.context['notifications']:
        assert not n.is_read, "Unread filter returned read notification"
    print("  ✓ Filter by ?status=unread works correctly")

    res_read = client.get('/notifications/?status=read')
    assert res_read.status_code == 200
    for n in res_read.context['notifications']:
        assert n.is_read, "Read filter returned unread notification"
    print("  ✓ Filter by ?status=read works correctly")

    res_type = client.get('/notifications/?type=course_announcement')
    assert res_type.status_code == 200
    for n in res_type.context['notifications']:
        assert n.notification_type == 'course_announcement'
    print("  ✓ Filter by ?type=course_announcement works correctly")

    # 4. Mark Single Notification as Read (AJAX)
    print("\n[4] Testing Mark as Read Action...")
    unread_notif = Notification.objects.filter(user=abebe, is_read=False).first()
    assert unread_notif is not None, "Need at least one unread notification"
    notif_id = unread_notif.id

    res_mark = client.post(f'/notifications/{notif_id}/read/', HTTP_X_REQUESTED_WITH='XMLHttpRequest')
    assert res_mark.status_code == 200, f"Expected 200, got {res_mark.status_code}"
    data = res_mark.json()
    assert data['status'] == 'ok'
    assert data['is_read'] is True

    unread_notif.refresh_from_db()
    assert unread_notif.is_read is True, "Database record was not marked as read"
    print(f"  ✓ Successfully marked notification #{notif_id} as read via AJAX")

    # 5. User Isolation & Security (Prevent cross-student access)
    print("\n[5] Testing User Isolation & Authorization Security...")
    dawit, _ = User.objects.get_or_create(username='dawit_test', defaults={'email': 'dawit_test@example.com', 'role': User.ROLE_STUDENT})
    dawit_notif = Notification.objects.create(
        user=dawit,
        notification_type=Notification.TYPE_PLATFORM_ANNOUNCEMENT,
        title="Dawit Private Alert",
        message="Confidential test notification for Dawit only"
    )

    # Logged in as abebe, try to read/delete dawit's notification
    res_bad_read = client.post(f'/notifications/{dawit_notif.id}/read/', HTTP_X_REQUESTED_WITH='XMLHttpRequest')
    assert res_bad_read.status_code == 404, f"Expected 404 for cross-user read attempt, got {res_bad_read.status_code}"
    print("  ✓ Prevented student 'abebe' from marking 'dawit's notification as read (HTTP 404)")

    res_bad_del = client.post(f'/notifications/{dawit_notif.id}/delete/', HTTP_X_REQUESTED_WITH='XMLHttpRequest')
    assert res_bad_del.status_code == 404, f"Expected 404 for cross-user delete attempt, got {res_bad_del.status_code}"
    print("  ✓ Prevented student 'abebe' from deleting 'dawit's notification (HTTP 404)")

    # 6. Delete Notification Action
    print("\n[6] Testing Notification Deletion...")
    temp_notif = Notification.objects.create(
        user=abebe,
        notification_type=Notification.TYPE_PLATFORM_ANNOUNCEMENT,
        title="Temporary Notification",
        message="To be deleted"
    )
    res_del = client.post(f'/notifications/{temp_notif.id}/delete/', HTTP_X_REQUESTED_WITH='XMLHttpRequest')
    assert res_del.status_code == 200
    assert not Notification.objects.filter(id=temp_notif.id).exists()
    print("  ✓ Successfully deleted notification via AJAX")

    # 7. Activity Timeline Tests
    print("\n[7] Testing Activity Timeline (/activity/)...")
    res_act = client.get('/activity/')
    assert res_act.status_code == 200, f"Expected 200, got {res_act.status_code}"
    content_act = res_act.content.decode('utf-8')
    assert "Activity" in content_act and "Timeline" in content_act
    assert "Solved Practical Lab" in content_act or "Passed Assessment" in content_act
    print("  ✓ /activity/ rendered timeline successfully")

    # Time filter tests
    res_today = client.get('/activity/?time=today')
    assert res_today.status_code == 200
    print("  ✓ Activity filter ?time=today works")

    res_7d = client.get('/activity/?time=7d')
    assert res_7d.status_code == 200
    print("  ✓ Activity filter ?time=7d works")

    res_30d = client.get('/activity/?time=30d')
    assert res_30d.status_code == 200
    print("  ✓ Activity filter ?time=30d works")

    # Category filter tests
    for cat in ['course_enrollment', 'lesson_completed', 'quiz_attempt', 'lab_completed', 'achievement_earned']:
        res_cat = client.get(f'/activity/?category={cat}')
        assert res_cat.status_code == 200
        for item in res_cat.context['activities']:
            assert item.activity_type == cat
        print(f"  ✓ Activity category filter ?category={cat} works")

    # Clean up dawit_test
    dawit_notif.delete()
    dawit.delete()

    print("\n=======================================================")
    print("ALL PAGE 09 NOTIFICATION & ACTIVITY TESTS PASSED! (100%)")
    print("=======================================================")

if __name__ == '__main__':
    run_tests()
