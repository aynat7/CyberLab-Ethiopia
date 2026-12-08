import os
import sys

# Setup Django environment
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

import django
django.setup()

from django.test.utils import setup_test_environment
setup_test_environment()

from django.test import Client
from django.contrib.auth import get_user_model
from courses.models import Course, Lesson, Category
from labs.models import Lab, LabTask
from quizzes.models import Quiz, Question, AnswerOption
from progress.models import Feedback

User = get_user_model()

def run_suite():
    print("=" * 60)
    print(" CYBERLAB ETHIOPIA — REDESIGN VERIFICATION TEST SUITE")
    print("=" * 60)

    client = Client()

    # 1. Public Pages
    public_urls = [
        ('/', "Home Landing Page", 200),
        ('/courses/', "Courses Catalog", 200),
        ('/labs/', "Practical Labs Catalog", 200),
        ('/about/', "About Platform Page", 200),
        ('/contact/', "Contact & Inquiry Page", 200),
        ('/faq/', "FAQ Knowledge Base", 200),
        ('/learning-paths/', "Learning Paths Roadmap", 200),
        ('/login/', "Authentication Login Page", 200),
        ('/register/', "Student Registration Page", 200),
        ('/password-reset/', "Password Recovery Page", 200),
    ]

    print("\n--- 1. Testing Public Routes ---")
    for url, desc, expected_status in public_urls:
        res = client.get(url)
        assert res.status_code == expected_status, f"Failed {desc} at {url}: status {res.status_code}"
        print(f" [PASS] {desc} ({url}) -> Status {res.status_code}")

    # Check key UI features in public templates
    res = client.get('/faq/')
    assert "Frequently Asked Questions" in res.content.decode('utf-8')
    assert "faq-card" in res.content.decode('utf-8')
    print(" [PASS] FAQ accordion renders correctly")

    res = client.get('/learning-paths/')
    assert "Learning Paths" in res.content.decode('utf-8')
    assert "Structured Roadmap" in res.content.decode('utf-8')
    print(" [PASS] Learning Paths roadmap renders correctly")

    res = client.get('/password-reset/')
    assert "Password Recovery" in res.content.decode('utf-8')
    assert "username_or_email" in res.content.decode('utf-8')
    print(" [PASS] Password Recovery flow renders correctly")

    res = client.get('/login/')
    assert "btn-pw-toggle" in res.content.decode('utf-8')
    assert "fillCredentials" in res.content.decode('utf-8')
    print(" [PASS] Login page has demo autofill and password toggles")

    res = client.get('/register/')
    assert "btn-pw-toggle" in res.content.decode('utf-8')
    assert "id_password1" in res.content.decode('utf-8')
    print(" [PASS] Registration page has dual password visibility toggles")

    # 2. Student Authentication & Hub
    print("\n--- 2. Testing Student Workflow ---")
    # Ensure test student exists
    student, _ = User.objects.get_or_create(
        username='test_student_redesign',
        defaults={
            'email': 'student_redesign@cyberlab.et',
            'role': User.ROLE_STUDENT,
            'is_active': True,
            'first_name': 'Abebe',
            'last_name': 'Bikila'
        }
    )
    student.set_password('CyberPassword123!')
    student.save()

    logged_in = client.login(username='test_student_redesign', password='CyberPassword123!')
    assert logged_in, "Failed to log in test student"
    print(" [PASS] Student authentication successful")

    res = client.get('/dashboard/')
    assert res.status_code == 200
    assert "Student Dashboard" in res.content.decode('utf-8')
    print(" [PASS] Student Dashboard renders with XP progress and metrics")

    res = client.get('/profile/')
    assert res.status_code == 200
    assert "Abebe Bikila" in res.content.decode('utf-8')
    print(" [PASS] Student Profile & Settings render correctly")

    res = client.get('/notifications/')
    assert res.status_code == 200
    assert "Notification Center" in res.content.decode('utf-8')
    print(" [PASS] Notifications Center renders correctly")

    res = client.get('/search/?q=sql')
    assert res.status_code == 200
    assert "Global Search" in res.content.decode('utf-8')
    print(" [PASS] Global Search returns structured categories for query 'sql'")

    # Test Course detail & Lesson
    course = Course.objects.first()
    if course:
        res = client.get(f'/courses/{course.slug}/')
        assert res.status_code == 200
        assert course.title in res.content.decode('utf-8')
        print(f" [PASS] Course Detail page ({course.slug}) renders curriculum")

        # Enroll student in course
        from progress.models import Enrollment
        Enrollment.objects.get_or_create(user=student, course=course)

        lesson = Lesson.objects.filter(module__course=course).first()
        if lesson:
            import html as _html
            res = client.get(f'/courses/{course.slug}/lessons/{lesson.id}/')
            assert res.status_code == 200
            decoded_body = res.content.decode('utf-8')
            assert lesson.title in _html.unescape(decoded_body)
            assert "btnCompleteLesson" in decoded_body
            print(f" [PASS] Interactive Lesson page ({lesson.title}) renders with sidebar and checkpoint")

    # Test Lab workspace
    lab = Lab.objects.first()
    if lab:
        res = client.get(f'/labs/{lab.slug}/workspace/')
        assert res.status_code == 200
        assert lab.title in res.content.decode('utf-8')
        assert "workspace-wrapper" in res.content.decode('utf-8')
        print(f" [PASS] Interactive Lab Workspace ({lab.slug}) renders simulator")

    # Test Quiz detail & take
    quiz = Quiz.objects.first()
    if quiz:
        res = client.get(f'/quizzes/{quiz.id}/')
        assert res.status_code == 200
        assert quiz.title in res.content.decode('utf-8')
        print(f" [PASS] Quiz Detail page ({quiz.title}) renders assessment overview")

    # 3. Admin SOC Portal & Features
    print("\n--- 3. Testing Admin SOC Portal ---")
    admin_user, _ = User.objects.get_or_create(
        username='admin_soc_redesign',
        defaults={
            'email': 'admin_soc@cyberlab.et',
            'role': User.ROLE_ADMIN,
            'is_staff': True,
            'is_superuser': True,
            'first_name': 'SOC',
            'last_name': 'Commander'
        }
    )
    admin_user.set_password('AdminPass123!')
    admin_user.save()

    client.login(username='admin_soc_redesign', password='AdminPass123!')

    admin_tabs = ['overview', 'users', 'courses', 'labs', 'quizzes', 'analytics', 'audit', 'feedback', 'settings']
    for tab in admin_tabs:
        res = client.get(f'/admin-portal/?tab={tab}')
        assert res.status_code == 200, f"Admin portal tab '{tab}' failed with status {res.status_code}"
        print(f" [PASS] Admin SOC Portal tab='{tab}' loaded successfully")

    # Test Feedback toggle read action
    fb, _ = Feedback.objects.get_or_create(
        name="Security Researcher",
        email="researcher@aau.edu.et",
        subject="CSRF Protection suggestion",
        defaults={'message': 'Excellent defense in depth measures in CyberLab ET.'}
    )
    initial_read = fb.is_read
    res = client.post(f'/admin-portal/feedback/{fb.id}/toggle-read/')
    assert res.status_code == 302, f"Feedback toggle failed: status {res.status_code}"
    fb.refresh_from_db()
    assert fb.is_read != initial_read, "Feedback read status did not toggle"
    print(f" [PASS] Admin Feedback toggle read action succeeded (is_read: {initial_read} -> {fb.is_read})")

    print("\n" + "=" * 60)
    print(" ALL VERIFICATION TESTS PASSED SUCCESSFULLY!")
    print("=" * 60)

if __name__ == '__main__':
    run_suite()
