import sys, os
sys.path.append('backend')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

import django
django.setup()

from django.test import Client
from django.contrib.auth import get_user_model
from labs.models import Lab, LabTask, LabProgress

User = get_user_model()

def test_workspace():
    print("=" * 60)
    print("TESTING REBUILT LAB WORKSPACE SUITE")
    print("=" * 60)

    # 1. Setup Student Client
    student, _ = User.objects.get_or_create(
        username='student_lab_tester',
        defaults={'email': 'student_tester@cyberlab.et', 'role': 'student'}
    )
    student.set_password('Pass1234!')
    student.save()

    client = Client()
    logged_in = client.login(username='student_lab_tester', password='Pass1234!')
    assert logged_in, "Failed to login as student"
    print("[PASS] Student authentication successful")

    # 2. Reset tester progress for sql-injection-lab
    sql_lab = Lab.objects.get(slug='sql-injection-lab')
    LabProgress.objects.filter(user=student, lab=sql_lab).delete()

    # 3. Test Loading Lab Workspace
    resp = client.get('/labs/sql-injection-lab/workspace/')
    assert resp.status_code == 200, f"Expected 200, got {resp.status_code}"
    content = resp.content.decode('utf-8')

    assert 'CyberBank Student Account Query Portal' in content, "Missing portal title"
    assert 'workspace-left-sticky' in content, "Missing sticky sidebar"
    assert 'flag-input-' in content, "Missing flag inputs"
    assert 'btnTabChallenges' in content, "Missing challenge subtab"
    assert 'lab_workspace.js' in content, "Missing lab_workspace.js script tag"
    print("[PASS] SQL Injection Workspace renders all components cleanly")

    # Verify no expected flag leakage in template HTML
    tasks = list(sql_lab.tasks.all())
    for t in tasks:
        assert t.expected_answer not in content, f"SECURITY LEAK: {t.expected_answer} leaked in workspace HTML!"
    print("[PASS] Zero expected flag leakage in workspace HTML source")

    # 4. Test Hint Reveal Endpoint
    task1 = tasks[0]
    hint_resp = client.post(f'/api/labs/{sql_lab.slug}/reveal-hint/', data={'task_id': task1.id}, content_type='application/json')
    assert hint_resp.status_code == 200, f"Hint API failed with {hint_resp.status_code}"
    hint_data = hint_resp.json()
    assert hint_data.get('success') is True, "Hint API returned success=False"
    assert hint_data.get('hint') == task1.hint, f"Hint mismatch: {hint_data.get('hint')}"
    print(f"[PASS] Hint revealed for Task 1: '{hint_data.get('hint')[:35]}...'")

    # 5. Test Flag Submission: Incorrect Answer
    bad_submit = client.post(f'/api/labs/{sql_lab.slug}/submit-task/', data={'task_id': task1.id, 'answer': 'FLAG{wrong_flag}'}, content_type='application/json')
    assert bad_submit.status_code == 200
    bad_data = bad_submit.json()
    assert bad_data.get('correct') is False, "Expected incorrect flag validation"
    print("[PASS] Incorrect flag properly rejected by backend validator")

    # 6. Test Flag Submission: Correct Answer Task 1
    good_submit_1 = client.post(f'/api/labs/{sql_lab.slug}/submit-task/', data={'task_id': task1.id, 'answer': task1.expected_answer}, content_type='application/json')
    assert good_submit_1.status_code == 200
    good_data_1 = good_submit_1.json()
    assert good_data_1.get('correct') is True, "Expected correct flag validation"
    assert good_data_1.get('score') == task1.points, f"Expected score {task1.points}, got {good_data_1.get('score')}"
    print(f"[PASS] Correct Task 1 flag validated (+{task1.points} pts awarded)")

    # 7. Test Duplicate Submission (No Duplicate Points)
    dup_submit = client.post(f'/api/labs/{sql_lab.slug}/submit-task/', data={'task_id': task1.id, 'answer': task1.expected_answer}, content_type='application/json')
    dup_data = dup_submit.json()
    assert dup_data.get('correct') is True
    assert dup_data.get('score') == task1.points, "Duplicate points awarded unexpectedly!"
    print("[PASS] Duplicate flag submission prevented duplicate points")

    # 8. Complete Remaining Tasks to test Full Lab Completion
    for t in tasks[1:]:
        sub = client.post(f'/api/labs/{sql_lab.slug}/submit-task/', data={'task_id': t.id, 'answer': t.expected_answer}, content_type='application/json')
        assert sub.status_code == 200
        d = sub.json()
        assert d.get('correct') is True

    # Check progress state
    prog = LabProgress.objects.get(user=student, lab=sql_lab)
    assert prog.completed is True, "Lab should be marked completed"
    assert prog.score == sql_lab.points, f"Expected total score {sql_lab.points}, got {prog.score}"
    print(f"[PASS] All {len(tasks)} tasks solved: Lab marked completed with {prog.score} pts")

    # 9. Test Lab Reset
    reset_resp = client.post(f'/labs/{sql_lab.slug}/reset/')
    assert reset_resp.status_code == 302, "Expected 302 redirect after reset"
    prog.refresh_from_db()
    assert prog.completed is False, "Lab should not be completed after reset"
    assert prog.score == 0, "Score should be reset to 0"
    assert prog.attempts == 2, f"Expected attempt #2, got {prog.attempts}"
    assert len(prog.history) == 1, "Expected 1 archived attempt in history"
    print("[PASS] Lab attempt reset and archived in history successfully")

    # 10. Test All Other Labs Workspaces
    all_labs = Lab.objects.filter(is_published=True)
    for l in all_labs:
        r = client.get(f'/labs/{l.slug}/workspace/')
        assert r.status_code == 200, f"Lab {l.slug} failed with status {r.status_code}"
    print(f"[PASS] All {all_labs.count()} published labs render workspace with status 200")

    print("=" * 60)
    print("ALL WORKSPACE TESTS PASSED PERFECTLY!")
    print("=" * 60)

if __name__ == '__main__':
    test_workspace()
