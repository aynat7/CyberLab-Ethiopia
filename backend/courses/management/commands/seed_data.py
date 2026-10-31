from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.utils import timezone
from courses.models import Category, Course, Module, Lesson
from quizzes.models import Quiz, Question, AnswerOption, QuizAttempt
from labs.models import Lab, LabProgress
from progress.models import Enrollment, LessonProgress, Achievement, UserAchievement, Feedback

User = get_user_model()


class Command(BaseCommand):
    help = 'Seeds initial educational data, courses, lessons, quizzes, labs, and demo users into CyberLab Django database.'

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE('Starting CyberLab Ethiopia data seeder...'))

        # 1. Demo Users
        admin_user, _ = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@cyberlab.local',
                'first_name': 'Admin',
                'last_name': 'User',
                'role': User.ROLE_ADMIN,
                'is_staff': True,
                'is_superuser': True,
                'university': 'Addis Ababa University',
            }
        )
        admin_user.set_password('password123')
        admin_user.save()

        abebe, _ = User.objects.get_or_create(
            username='abebe',
            defaults={
                'email': 'abebe@student.local',
                'first_name': 'Abebe',
                'last_name': 'Tadesse',
                'role': User.ROLE_STUDENT,
                'university': 'Addis Ababa University',
            }
        )
        abebe.set_password('password123')
        abebe.save()

        tigist, _ = User.objects.get_or_create(
            username='tigist',
            defaults={
                'email': 'tigist@student.local',
                'first_name': 'Tigist',
                'last_name': 'Haile',
                'role': User.ROLE_STUDENT,
                'university': 'Jimma University',
            }
        )
        tigist.set_password('password123')
        tigist.save()

        dawit, _ = User.objects.get_or_create(
            username='dawit',
            defaults={
                'email': 'dawit@student.local',
                'first_name': 'Dawit',
                'last_name': 'Kebede',
                'role': User.ROLE_STUDENT,
                'university': 'Hawassa University',
            }
        )
        dawit.set_password('password123')
        dawit.save()
        self.stdout.write(self.style.SUCCESS('[OK] Seeded Demo Accounts (Admin & Students)'))

        # 2. Categories
        cat_data = [
            ('Foundations', 'foundations', 'bi-shield-shaded', 'Fundamental security principles and core concepts.'),
            ('Web Security', 'web-security', 'bi-globe', 'OWASP Top 10 vulnerabilities, web attacks and defenses.'),
            ('Network Security', 'network-security', 'bi-hdd-network', 'TCP/IP architecture, protocol analysis, and traffic inspection.'),
            ('Systems & Linux', 'systems-linux', 'bi-terminal', 'Linux hardening, command line tools, and privilege escalation.'),
            ('Defensive Ops', 'defensive-ops', 'bi-lock-fill', 'Blue teaming, secure architecture, and incident response.'),
        ]
        cats = {}
        for name, slug, icon, desc in cat_data:
            cat, _ = Category.objects.get_or_create(slug=slug, defaults={'name': name, 'icon': icon, 'description': desc})
            cats[slug] = cat
        self.stdout.write(self.style.SUCCESS('[OK] Seeded Course Categories'))

        # 3. Courses
        course_data = [
            (cats['foundations'], 'Introduction to Cybersecurity', 'intro-cybersecurity',
             'Beginner overview of security concepts, threat actors, and defensive principles.',
             'Cybersecurity is the practice of protecting computer systems, networks, and data from digital attacks.',
             'beginner', 4.0, 1),
            (cats['foundations'], 'The CIA Triad', 'the-cia-triad',
             'Deep dive into Confidentiality, Integrity, and Availability - the core pillars of security.',
             'Learn the foundational model of information security with real-world case studies.',
             'beginner', 3.0, 2),
            (cats['systems-linux'], 'Linux Fundamentals for Security', 'linux-fundamentals',
             'Essential Linux commands, permissions, filesystem hierarchy, and shell security.',
             'Linux powers the majority of servers and security tools. Master the command line.',
             'beginner', 5.0, 3),
            (cats['network-security'], 'Networking Fundamentals', 'networking-fundamentals',
             'OSI model, TCP/IP stack, DNS, subnets, packet flow, and network security concepts.',
             'Understand how computer networks communicate and how attackers intercept traffic.',
             'beginner', 4.5, 4),
            (cats['network-security'], 'HTTP and HTTPS Deep Dive', 'http-and-https',
             'Inspect HTTP requests, headers, status codes, cookies, and TLS handshake security.',
             'Master the core protocol of the web and learn how HTTPS encrypts traffic.',
             'beginner', 3.5, 5),
            (cats['web-security'], 'SQL Injection Attacks', 'sql-injection',
             'Understand SQL injection mechanisms, union-based extraction, and parameterized query defense.',
             'Explore how improper input sanitization leads to complete database compromise and how to fix it.',
             'intermediate', 6.0, 6),
            (cats['web-security'], 'Cross-Site Scripting (XSS)', 'cross-site-scripting',
             'Reflected, Stored, and DOM-based XSS, cookie theft, and contextual output encoding.',
             'Learn how attacker scripts run in victim browsers and implement robust defenses.',
             'intermediate', 5.5, 7),
            (cats['web-security'], 'Authentication and Authorization', 'auth-and-access-control',
             'Password hashing, bcrypt, session fixation, token security, and Role-Based Access Control.',
             'Build secure login systems, manage user sessions safely, and prevent privilege escalation.',
             'intermediate', 5.0, 8),
            (cats['web-security'], 'Insecure Direct Object References', 'idor-vulnerabilities',
             'Discover how missing authorization checks allow unauthorized access to user records.',
             'Understand access control failures and implement server-side ownership validation.',
             'intermediate', 4.0, 9),
        ]
        courses = {}
        for cat, title, slug, short_desc, desc, diff, dur, order in course_data:
            c, _ = Course.objects.get_or_create(
                slug=slug,
                defaults={
                    'category': cat,
                    'title': title,
                    'short_desc': short_desc,
                    'description': desc,
                    'difficulty': diff,
                    'duration_hours': dur,
                    'sort_order': order,
                    'is_published': True,
                    'created_by': admin_user,
                }
            )
            courses[slug] = c
        self.stdout.write(self.style.SUCCESS(f'[OK] Seeded {len(courses)} Courses'))

        # 4. Modules & Lessons for Course 1, 6, 7
        c1 = courses['intro-cybersecurity']
        c1_m1, _ = Module.objects.get_or_create(course=c1, title='Core Concepts', defaults={'description': 'Intro to cybersecurity', 'sort_order': 1})
        Lesson.objects.get_or_create(
            module=c1_m1, course=c1, title='Defining Cybersecurity',
            defaults={
                'content': '''<h2>What is Cybersecurity?</h2>
<p>Cybersecurity is the practice of protecting systems, networks, and data from digital attacks. It ensures data confidentiality, system integrity, and service availability across all digital touchpoints.</p>
<h3>Core Objectives:</h3>
<ul>
  <li><strong>Confidentiality:</strong> Preventing unauthorized data disclosure.</li>
  <li><strong>Integrity:</strong> Protecting data from unauthorized modification.</li>
  <li><strong>Availability:</strong> Ensuring timely and reliable access to systems.</li>
</ul>''',
                'duration_mins': 20,
                'sort_order': 1,
            }
        )
        Lesson.objects.get_or_create(
            module=c1_m1, course=c1, title='The Threat Landscape',
            defaults={
                'content': '''<h2>The Modern Threat Landscape</h2>
<p>Modern cyber threats range from automated bot scans to sophisticated nation-state campaigns. Understanding threat actor motivations helps organizations prioritize defenses.</p>
<ul>
  <li><strong>Cybercriminals:</strong> Financially motivated (ransomware, banking fraud).</li>
  <li><strong>Hacktivists:</strong> Politically or socially motivated.</li>
  <li><strong>Script Kiddies:</strong> Unskilled individuals using automated tools.</li>
</ul>''',
                'duration_mins': 25,
                'sort_order': 2,
            }
        )

        c6 = courses['sql-injection']
        c6_m1, _ = Module.objects.get_or_create(course=c6, title='Mechanics of SQLi', defaults={'description': 'How SQL injection operates', 'sort_order': 1})
        Lesson.objects.get_or_create(
            module=c6_m1, course=c6, title='How SQL Injection Works',
            defaults={
                'content': '''<h2>Understanding SQL Injection</h2>
<p>SQL Injection (SQLi) occurs when untrusted user input is directly concatenated into a dynamic SQL query, changing the query structure executed by the database engine.</p>
<div class="terminal"><div class="terminal-body"><code class="text-danger"># Vulnerable Query Concatenation:
query = f"SELECT * FROM users WHERE username = '{user_input}'"</code></div></div>
<h3>Parameterized Defense:</h3>
<div class="terminal"><div class="terminal-body"><code class="text-success"># Django ORM handles parameterization automatically:
User.objects.filter(username=user_input)</code></div></div>''',
                'duration_mins': 30,
                'sort_order': 1,
            }
        )

        c7 = courses['cross-site-scripting']
        c7_m1, _ = Module.objects.get_or_create(course=c7, title='Cross-Site Scripting Fundamentals', defaults={'description': 'XSS types and prevention', 'sort_order': 1})
        Lesson.objects.get_or_create(
            module=c7_m1, course=c7, title='Types of XSS',
            defaults={
                'content': '''<h2>Types of Cross-Site Scripting</h2>
<p>Cross-Site Scripting (XSS) is an injection flaw where malicious scripts are injected into otherwise trusted web pages viewed by other users.</p>
<ul>
  <li><strong>Stored XSS:</strong> Injected code is saved in the database and served to all viewers.</li>
  <li><strong>Reflected XSS:</strong> Injected code is reflected off the web server in an immediate error response or search result.</li>
  <li><strong>DOM-based XSS:</strong> Vulnerability exists entirely in client-side script modifying the DOM.</li>
</ul>''',
                'duration_mins': 25,
                'sort_order': 1,
            }
        )
        self.stdout.write(self.style.SUCCESS('[OK] Seeded Modules & Lessons'))

        # 5. Interactive Labs
        lab_data = [
            (courses['sql-injection'], 'SQL Injection Awareness Lab', 'sql-injection-lab',
             'Experience SQL injection in a completely safe fictional simulation. Learn to recognize injection patterns and see how parameterized queries prevent attacks.',
             'Identify SQL injection patterns; Understand vulnerable vs safe queries; See how parameterized queries prevent injection',
             'intermediate', 'simulation', 1),
            (courses['cross-site-scripting'], 'XSS Awareness Lab', 'xss-lab',
             'Explore cross-site scripting in an isolated simulation. Understand how XSS payloads work and how output encoding prevents script execution.',
             'Identify XSS payloads; Understand unsafe vs safe rendering; Apply HTML encoding and CSP',
             'intermediate', 'simulation', 2),
            (courses['auth-and-access-control'], 'Authentication Security Lab', 'auth-security-lab',
             'Analyze authentication implementations and learn what makes authentication systems secure or vulnerable to brute force and session fixation.',
             'Identify weak authentication patterns; Understand session fixation; Learn password storage security',
             'intermediate', 'simulation', 3),
            (courses['idor-vulnerabilities'], 'IDOR Awareness Lab', 'idor-lab',
             'See how Insecure Direct Object Reference vulnerabilities work in a fictional multi-user simulation, and how server-side authorization checks prevent unauthorized access.',
             'Understand IDOR mechanics; See how missing authorization exposes data; Implement server-side authorization',
             'intermediate', 'simulation', 4),
            (courses['http-and-https'], 'HTTP Security Headers Lab', 'http-headers-lab',
             'Learn about HTTP security headers that protect web applications. Understand what each header does and how to configure them correctly.',
             'Identify essential security headers; Understand each headers protection; Learn correct header configuration',
             'beginner', 'reference', 5),
            (None, 'Password Security Lab', 'password-lab',
             'Explore password security: strength analysis, common weak passwords, and how hashing protects stored credentials.',
             'Analyze password strength; Understand hashing vs encryption; Recognize weak passwords',
             'beginner', 'simulation', 6),
        ]
        for course, title, slug, desc, objs, diff, ltype, order in lab_data:
            Lab.objects.get_or_create(
                slug=slug,
                defaults={
                    'course': course,
                    'title': title,
                    'description': desc,
                    'objectives': objs,
                    'difficulty': diff,
                    'lab_type': ltype,
                    'is_published': True,
                    'sort_order': order,
                }
            )
        self.stdout.write(self.style.SUCCESS('[OK] Seeded 6 Interactive Labs'))

        # 6. Quizzes & Questions
        q1, _ = Quiz.objects.get_or_create(
            course=c1,
            title='Cybersecurity Foundations Quiz',
            defaults={'description': 'Test your understanding of fundamental security principles.', 'passing_score': 70, 'time_limit_mins': 15, 'max_attempts': 3}
        )
        q1_questions = [
            ('Which of the following BEST defines cybersecurity?',
             'Cybersecurity is the broad practice of protecting digital systems, networks, and data from attacks.', 1, 1,
             [('Installing antivirus software only', False), ('Protecting systems, networks, and data from digital attacks', True), ('Only securing web browser connections', False), ('Creating complex passwords once a year', False)]),
            ('What does CIA stand for in the CIA Triad?',
             'Confidentiality, Integrity, Availability is the foundational security model.', 1, 2,
             [('Confidentiality, Integrity, Availability', True), ('Control, Investigation, Analysis', False), ('Cryptography, Identity, Authentication', False), ('Compliance, Intrusion, Audit', False)]),
            ('Which threat actor is primarily motivated by financial gain?',
             'Cybercriminals target financial gain through fraud, theft, and ransomware.', 1, 3,
             [('Nation-state actors', False), ('Hacktivists', False), ('Cybercriminals', True), ('Script kiddies', False)]),
        ]
        for qtext, exp, pts, ord_idx, opts in q1_questions:
            qn, _ = Question.objects.get_or_create(quiz=q1, sort_order=ord_idx, defaults={'question': qtext, 'explanation': exp, 'points': pts})
            for o_idx, (otext, is_c) in enumerate(opts, start=1):
                AnswerOption.objects.get_or_create(question=qn, sort_order=o_idx, defaults={'option_text': otext, 'is_correct': is_c})

        q6, _ = Quiz.objects.get_or_create(
            course=c6,
            title='SQL Injection Knowledge Check',
            defaults={'description': 'Verify your understanding of SQLi prevention and parameterized queries.', 'passing_score': 75, 'time_limit_mins': 20, 'max_attempts': 3}
        )
        q6_questions = [
            ('What is the PRIMARY cause of SQL injection vulnerabilities?',
             'SQLi occurs when user input is concatenated directly into SQL queries.', 2, 1,
             [('Weak passwords in the database', False), ('Concatenating untrusted input into SQL queries', True), ('Missing firewall rules', False), ('Not using HTTPS', False)]),
            ('Which defense is MOST effective against SQL injection?',
             'Parameterized queries/prepared statements separate data from code execution.', 2, 2,
             [('Input validation alone', False), ('Web Application Firewall (WAF)', False), ('Parameterized queries / prepared statements', True), ('Encoding HTML entities', False)]),
        ]
        for qtext, exp, pts, ord_idx, opts in q6_questions:
            qn, _ = Question.objects.get_or_create(quiz=q6, sort_order=ord_idx, defaults={'question': qtext, 'explanation': exp, 'points': pts})
            for o_idx, (otext, is_c) in enumerate(opts, start=1):
                AnswerOption.objects.get_or_create(question=qn, sort_order=o_idx, defaults={'option_text': otext, 'is_correct': is_c})
        self.stdout.write(self.style.SUCCESS('[OK] Seeded Quizzes, Questions, and Options'))

        # 7. Achievements
        ach_data = [
            ('First Login', 'Welcome to CyberLab Ethiopia! Your security journey begins.', '🎉', '#00d4ff', 'first_login'),
            ('Course Enrolled', 'Enrolled in your first cybersecurity course. Knowledge is power!', '📚', '#1a6ef7', 'first_enrollment'),
            ('First Lesson Done', 'Completed your first lesson. Keep the momentum going!', '✅', '#00ff88', 'first_lesson'),
            ('Quiz Champion', 'Scored 100% on a cybersecurity quiz. Outstanding knowledge!', '🏆', '#ffd700', 'quiz_perfect'),
            ('Lab Explorer', 'Completed your first interactive cybersecurity lab.', '🔬', '#a855f7', 'first_lab'),
            ('SQL Defender', 'Completed the SQL Injection course.', '🛡️', '#ff6b35', 'course_sql'),
        ]
        for name, desc, icon, color, crit in ach_data:
            Achievement.objects.get_or_create(criteria=crit, defaults={'name': name, 'description': desc, 'icon': icon, 'badge_color': color})
        self.stdout.write(self.style.SUCCESS('[OK] Seeded Achievements'))

        # 8. Enrollments & Sample Progress for Abebe
        enr, _ = Enrollment.objects.get_or_create(user=abebe, course=c1, defaults={'progress': 50.00})
        enr2, _ = Enrollment.objects.get_or_create(user=abebe, course=c6, defaults={'progress': 100.00})

        first_lesson = Lesson.objects.filter(course=c1).first()
        if first_lesson:
            LessonProgress.objects.get_or_create(user=abebe, lesson=first_lesson, defaults={'course': c1, 'completed': True, 'completed_at': timezone.now()})

        # Lab progress
        first_lab = Lab.objects.filter(slug='sql-injection-lab').first()
        if first_lab:
            LabProgress.objects.get_or_create(user=abebe, lab=first_lab, defaults={'completed': True, 'score': 100, 'attempts': 1, 'completed_at': timezone.now()})

        # Quiz attempt
        QuizAttempt.objects.get_or_create(
            user=abebe,
            quiz=q1,
            defaults={'score': 100.00, 'max_score': 100.00, 'passed': True, 'completed_at': timezone.now()}
        )

        # Unlock achievements for Abebe
        for ach in Achievement.objects.filter(criteria__in=['first_login', 'first_enrollment', 'first_lesson', 'quiz_perfect']):
            UserAchievement.objects.get_or_create(user=abebe, achievement=ach)

        # Sample Feedback
        Feedback.objects.get_or_create(
            user=abebe,
            subject='Course Feedback',
            defaults={
                'name': 'Abebe Tadesse',
                'email': 'abebe@student.local',
                'message': 'The interactive SQL injection and XSS simulations are extremely helpful for university students in Ethiopia!',
                'is_read': False,
            }
        )

        self.stdout.write(self.style.SUCCESS('[SUCCESS] CyberLab Ethiopia database seeding complete!'))
