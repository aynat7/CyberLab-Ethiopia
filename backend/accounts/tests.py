from django.test import TestCase, Client
from django.contrib.auth import get_user_model
from django.urls import reverse
from courses.models import Course, Category, Module, Lesson
from quizzes.models import Quiz, Question, AnswerOption, QuizAttempt
from labs.models import Lab, LabProgress
from progress.models import Enrollment, LessonProgress

User = get_user_model()


class AuthenticationAndRoleTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.student = User.objects.create_user(
            username='teststudent',
            email='student@test.local',
            password='Password123!',
            role=User.ROLE_STUDENT,
            university='Addis Ababa University'
        )
        self.admin = User.objects.create_user(
            username='testadmin',
            email='admin@test.local',
            password='Password123!',
            role=User.ROLE_ADMIN,
            is_staff=True
        )

    def test_student_login_and_role_access(self):
        login_success = self.client.login(username='teststudent', password='Password123!')
        self.assertTrue(login_success)

        # Student can access student dashboard
        res = self.client.get(reverse('student_dashboard'))
        self.assertEqual(res.status_code, 200)

        # Student cannot access admin dashboard (redirects)
        admin_res = self.client.get(reverse('admin_dashboard'))
        self.assertEqual(admin_res.status_code, 302)

    def test_admin_access(self):
        self.client.login(username='testadmin', password='Password123!')
        res = self.client.get(reverse('admin_dashboard'))
        self.assertEqual(res.status_code, 200)


class CourseAndEnrollmentTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.student = User.objects.create_user(
            username='learner',
            password='Password123!',
            role=User.ROLE_STUDENT
        )
        self.cat = Category.objects.create(name='Web Security', slug='web-sec')
        self.course = Course.objects.create(
            category=self.cat,
            title='SQL Injection Defense',
            slug='sqli-defense',
            description='Test course description',
            difficulty=Course.DIFFICULTY_INTERMEDIATE,
            is_published=True
        )
        self.module = Module.objects.create(course=self.course, title='Module 1', sort_order=1)
        self.lesson = Lesson.objects.create(
            module=self.module,
            course=self.course,
            title='Lesson 1',
            content='<p>Content</p>',
            sort_order=1
        )

    def test_course_list_and_detail(self):
        res = self.client.get(reverse('course_list'))
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'SQL Injection Defense')

        detail_res = self.client.get(reverse('course_detail', kwargs={'slug': 'sqli-defense'}))
        self.assertEqual(detail_res.status_code, 200)

    def test_enrollment_and_progress(self):
        self.client.login(username='learner', password='Password123!')
        enroll_res = self.client.get(reverse('enroll_course', kwargs={'slug': 'sqli-defense'}), follow=True)
        self.assertEqual(enroll_res.status_code, 200)

        # Verify DB enrollment
        enr = Enrollment.objects.filter(user=self.student, course=self.course).first()
        self.assertIsNotNone(enr)
        self.assertEqual(float(enr.progress), 0.0)

        # Mark lesson completed via API
        api_res = self.client.post(reverse('api_lesson_complete', kwargs={'lesson_id': self.lesson.id}))
        self.assertEqual(api_res.status_code, 200)

        enr.refresh_from_db()
        self.assertEqual(float(enr.progress), 100.0)


class QuizScoringTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.student = User.objects.create_user(username='quiztaker', password='Password123!')
        self.course = Course.objects.create(title='Testing Course', slug='test-c', description='Desc')
        self.quiz = Quiz.objects.create(course=self.course, title='Test Quiz', passing_score=70)

        self.q1 = Question.objects.create(quiz=self.quiz, question='What is 2+2?', points=1)
        self.o1_wrong = AnswerOption.objects.create(question=self.q1, option_text='3', is_correct=False)
        self.o1_right = AnswerOption.objects.create(question=self.q1, option_text='4', is_correct=True)

    def test_quiz_scoring_submission(self):
        self.client.login(username='quiztaker', password='Password123!')

        # Submit correct answer
        post_data = {f'question_{self.q1.id}': self.o1_right.id}
        res = self.client.post(reverse('take_quiz', kwargs={'quiz_id': self.quiz.id}), post_data)
        self.assertEqual(res.status_code, 200)

        attempt = QuizAttempt.objects.filter(user=self.student, quiz=self.quiz).first()
        self.assertIsNotNone(attempt)
        self.assertEqual(float(attempt.score), 100.0)
        self.assertTrue(attempt.passed)


class LabSimulationTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.student = User.objects.create_user(username='labuser', password='Password123!')
        self.lab = Lab.objects.create(
            title='SQLi Lab',
            slug='sql-injection-lab',
            description='Test lab description',
            objectives='Test obj',
            is_published=True
        )

    def test_lab_page_and_completion(self):
        self.client.login(username='labuser', password='Password123!')
        res = self.client.get(reverse('lab_detail', kwargs={'slug': 'sql-injection-lab'}))
        self.assertEqual(res.status_code, 200)

        complete_res = self.client.post(reverse('api_lab_complete', kwargs={'slug': 'sql-injection-lab'}))
        self.assertEqual(complete_res.status_code, 200)

        prog = LabProgress.objects.filter(user=self.student, lab=self.lab).first()
        self.assertIsNotNone(prog)
        self.assertTrue(prog.completed)
