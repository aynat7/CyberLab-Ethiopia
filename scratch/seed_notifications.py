import os
import sys
import django
from datetime import timedelta

sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'backend'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model
from django.utils import timezone
from courses.models import Course, Lesson
from labs.models import Lab
from quizzes.models import Quiz
from progress.models import Notification, StudentActivity, Enrollment, LessonProgress, Achievement, UserAchievement

User = get_user_model()

def seed():
    abebe = User.objects.filter(username='abebe').first()
    if not abebe:
        print("User 'abebe' not found.")
        return

    now = timezone.now()

    # Clear existing notifications and activities for abebe to ensure a clean realistic seed
    Notification.objects.filter(user=abebe).delete()
    StudentActivity.objects.filter(user=abebe).delete()
    print("Cleared existing notifications and activities for abebe.")

    # 1. Course announcement notification
    notif1 = Notification.objects.create(
        user=abebe,
        notification_type=Notification.TYPE_COURSE_ANNOUNCEMENT,
        title="New Course: Offensive Security & Ethical Hacking",
        message="A brand-new advanced penetration testing track is now live! Explore vulnerability exploitation, reverse engineering, and threat mitigation.",
        target_url="/courses/",
        is_read=False,
        created_at=now - timedelta(hours=2)
    )

    # 2. Platform announcement
    notif2 = Notification.objects.create(
        user=abebe,
        notification_type=Notification.TYPE_PLATFORM_ANNOUNCEMENT,
        title="Platform Update: Interactive Terminal Workspace v2.0",
        message="We've enhanced the safe simulated terminal in our cyber labs with expanded command sets and syntax highlighting.",
        target_url="/labs/",
        is_read=False,
        created_at=now - timedelta(hours=5)
    )

    # 3. Enrollment notification + activity
    web_course = Course.objects.filter(slug__icontains='web').first() or Course.objects.first()
    course_url = f"/courses/{web_course.slug}/" if web_course else "/courses/"
    course_title = web_course.title if web_course else "Web Security Fundamentals"

    notif3 = Notification.objects.create(
        user=abebe,
        notification_type=Notification.TYPE_ENROLLMENT,
        title=f"Enrolled in {course_title}",
        message=f"Welcome aboard! You have officially enrolled in {course_title}. Your learning milestones have been initialized.",
        target_url=course_url,
        is_read=True,
        created_at=now - timedelta(days=4)
    )
    act1 = StudentActivity.objects.create(
        user=abebe,
        activity_type=StudentActivity.TYPE_ENROLLMENT,
        title=f"Enrolled in {course_title}",
        description=f"Joined the course with complete access to modules, interactive quizzes, and practical exercises.",
        target_url=course_url,
        created_at=now - timedelta(days=4)
    )

    # 4. Lesson completed notification + activity
    lesson = Lesson.objects.first()
    lesson_url = f"/courses/{lesson.course.slug}/lessons/{lesson.id}/" if lesson else "/courses/"
    lesson_title = lesson.title if lesson else "Introduction to Cybersecurity Triad"

    notif4 = Notification.objects.create(
        user=abebe,
        notification_type=Notification.TYPE_LESSON_COMPLETED,
        title=f"Lesson Completed: {lesson_title}",
        message=f"Great progress! You successfully reviewed the lesson materials, completed the code example, and verified knowledge checkpoint.",
        target_url=lesson_url,
        is_read=True,
        created_at=now - timedelta(days=3)
    )
    act2 = StudentActivity.objects.create(
        user=abebe,
        activity_type=StudentActivity.TYPE_LESSON,
        title=f"Completed {lesson_title}",
        description="Mastered core concepts and successfully answered the checkpoint evaluation question.",
        target_url=lesson_url,
        created_at=now - timedelta(days=3)
    )

    # 5. Lab completed notification + activity
    sql_lab = Lab.objects.filter(category__icontains='SQL').first() or Lab.objects.first()
    lab_url = f"/labs/{sql_lab.slug}/" if sql_lab else "/labs/"
    lab_title = sql_lab.title if sql_lab else "SQL Injection Authentication Bypass"

    notif5 = Notification.objects.create(
        user=abebe,
        notification_type=Notification.TYPE_LAB_COMPLETED,
        title=f"Practical Lab Solved: {lab_title}",
        message=f"Congratulations! You exploited the vulnerability in the simulated workspace and retrieved the target security flag (+100 pts).",
        target_url=lab_url,
        is_read=False,
        created_at=now - timedelta(days=1, hours=4)
    )
    act3 = StudentActivity.objects.create(
        user=abebe,
        activity_type=StudentActivity.TYPE_LAB,
        title=f"Solved Practical Lab: {lab_title}",
        description="Successfully bypassed authentication simulation and secured the authorization token.",
        target_url=lab_url,
        created_at=now - timedelta(days=1, hours=4)
    )

    # 6. Quiz assessment notification + activity
    quiz = Quiz.objects.first()
    quiz_url = f"/quizzes/{quiz.id}/" if quiz else "/courses/"
    quiz_title = quiz.title if quiz else "Web Application Vulnerabilities Quiz"

    notif6 = Notification.objects.create(
        user=abebe,
        notification_type=Notification.TYPE_QUIZ_RESULT,
        title=f"Quiz Assessment Passed: {quiz_title}",
        message=f"You passed '{quiz_title}' with a score of 92%! All primary security requirements were answered correctly.",
        target_url=quiz_url,
        is_read=False,
        created_at=now - timedelta(hours=18)
    )
    act4 = StudentActivity.objects.create(
        user=abebe,
        activity_type=StudentActivity.TYPE_QUIZ,
        title=f"Passed Assessment: {quiz_title}",
        description="Scored 92% (Exceeded passing threshold of 75%). Topic performance: SQLi (100%), XSS (88%).",
        target_url=quiz_url,
        created_at=now - timedelta(hours=18)
    )

    # 7. Achievement unlocked notification + activity
    notif7 = Notification.objects.create(
        user=abebe,
        notification_type=Notification.TYPE_ACHIEVEMENT,
        title="Achievement Unlocked: Cyber Defender Level 1 🛡️",
        message="You earned the 'Cyber Defender Level 1' badge for completing 5 cybersecurity learning milestones!",
        target_url="/profile/#achievements",
        is_read=False,
        created_at=now - timedelta(hours=12)
    )
    act5 = StudentActivity.objects.create(
        user=abebe,
        activity_type=StudentActivity.TYPE_ACHIEVEMENT,
        title="Badge Earned: Cyber Defender Level 1 🛡️",
        description="Unlocked recognition badge for consistent progress and high assessment performance.",
        target_url="/profile/#achievements",
        created_at=now - timedelta(hours=12)
    )

    print(f"Successfully seeded {Notification.objects.filter(user=abebe).count()} notifications and {StudentActivity.objects.filter(user=abebe).count()} activities for abebe.")

if __name__ == '__main__':
    seed()

