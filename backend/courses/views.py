import json
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Count, Q, Case, When, Value, IntegerField

from .models import Course, Category, Lesson, Module
from progress.models import Enrollment, LessonProgress


def course_list_view(request):
    search_query = request.GET.get('q', '').strip()
    category_slug = request.GET.get('category', '').strip()
    difficulty = request.GET.get('difficulty', '').strip()
    duration_filter = request.GET.get('duration', '').strip()
    sort_option = request.GET.get('sort', 'popular').strip()

    # Base Queryset with annotations
    courses_qs = Course.objects.filter(is_published=True).select_related('category', 'created_by').annotate(
        enrollment_count=Count('enrollments', distinct=True),
        lesson_count=Count('lessons', distinct=True),
        module_count=Count('modules', distinct=True)
    )

    # 1. Search filter
    if search_query:
        courses_qs = courses_qs.filter(
            Q(title__icontains=search_query) |
            Q(description__icontains=search_query) |
            Q(short_desc__icontains=search_query) |
            Q(category__name__icontains=search_query)
        )

    # 2. Category filter
    if category_slug:
        courses_qs = courses_qs.filter(
            Q(category__slug=category_slug) | Q(category__name__iexact=category_slug)
        )

    # 3. Difficulty filter
    if difficulty in ['beginner', 'intermediate', 'advanced']:
        courses_qs = courses_qs.filter(difficulty=difficulty)

    # 4. Duration filter
    if duration_filter == 'short':
        courses_qs = courses_qs.filter(duration_hours__lt=3.0)
    elif duration_filter == 'medium':
        courses_qs = courses_qs.filter(duration_hours__gte=3.0, duration_hours__lte=5.0)
    elif duration_filter == 'long':
        courses_qs = courses_qs.filter(duration_hours__gt=5.0)

    # 5. Sorting options
    if sort_option == 'newest':
        courses_qs = courses_qs.order_by('-created_at')
    elif sort_option == 'difficulty':
        difficulty_order = Case(
            When(difficulty='beginner', then=Value(1)),
            When(difficulty='intermediate', then=Value(2)),
            When(difficulty='advanced', then=Value(3)),
            default=Value(4),
            output_field=IntegerField()
        )
        courses_qs = courses_qs.annotate(diff_level=difficulty_order).order_by('diff_level', 'title')
    elif sort_option == 'duration_asc':
        courses_qs = courses_qs.order_by('duration_hours', 'title')
    elif sort_option == 'duration_desc':
        courses_qs = courses_qs.order_by('-duration_hours', 'title')
    else:  # default: popular
        courses_qs = courses_qs.order_by('-enrollment_count', 'sort_order', '-created_at')

    # Categories list with course counts
    categories = Category.objects.annotate(
        total_courses=Count('courses', filter=Q(courses__is_published=True))
    ).order_by('name')

    # Total matching courses count
    total_matching_count = courses_qs.count()

    # Student enrollments mapping
    enrollments_dict = {}
    enrolled_course_ids = []
    if request.user.is_authenticated:
        for enr in Enrollment.objects.filter(user=request.user):
            enrollments_dict[enr.course_id] = {
                'progress': float(enr.progress),
                'is_completed': enr.progress >= 100,
            }
            enrolled_course_ids.append(enr.course_id)

    # Featured courses (flagship courses, e.g. top enrolled or curated)
    featured_courses_qs = Course.objects.filter(is_published=True).select_related('category', 'created_by').annotate(
        enrollment_count=Count('enrollments', distinct=True),
        lesson_count=Count('lessons', distinct=True)
    ).order_by('-enrollment_count', 'sort_order')[:3]

    for fc in featured_courses_qs:
        enr_info = enrollments_dict.get(fc.id)
        fc.is_enrolled = enr_info is not None
        fc.progress_percent = enr_info['progress'] if enr_info else 0
        fc.is_completed = enr_info['is_completed'] if enr_info else False

    # Recommended courses for logged-in students (courses not yet enrolled)
    recommended_courses = []
    if request.user.is_authenticated:
        recommended_courses = Course.objects.filter(is_published=True).exclude(
            id__in=enrolled_course_ids
        ).select_related('category').annotate(
            lesson_count=Count('lessons', distinct=True)
        )[:3]

    # Pagination: 6 courses per page (clean 3-column desktop grid)
    paginator = Paginator(courses_qs, 6)
    page_number = request.GET.get('page', 1)
    try:
        page_obj = paginator.get_page(page_number)
    except (PageNotAnInteger, EmptyPage):
        page_obj = paginator.get_page(1)

    # Attach enrollment data to current page items
    for course in page_obj:
        enr_info = enrollments_dict.get(course.id)
        course.is_enrolled = enr_info is not None
        course.progress_percent = enr_info['progress'] if enr_info else 0
        course.is_completed = enr_info['is_completed'] if enr_info else False

    # Build clean query string for pagination links preserving active filters
    query_params = request.GET.copy()
    if 'page' in query_params:
        del query_params['page']
    base_query_string = query_params.urlencode()

    # Check if any filter is active
    has_active_filters = bool(search_query or category_slug or difficulty or duration_filter or (sort_option and sort_option != 'popular'))

    # JSON catalog for instant client-side live search
    catalog_items = []
    for c in Course.objects.filter(is_published=True).select_related('category'):
        catalog_items.append({
            'id': c.id,
            'title': c.title,
            'slug': c.slug,
            'category': c.category.name if c.category else 'General',
            'category_slug': c.category.slug if c.category else '',
            'difficulty': c.difficulty,
            'difficulty_display': c.get_difficulty_display(),
            'duration': float(c.duration_hours or 0),
            'short_desc': c.short_desc or '',
            'url': f'/courses/{c.slug}/',
            'is_enrolled': c.id in enrolled_course_ids,
        })

    context = {
        'page_obj': page_obj,
        'courses': page_obj,
        'total_matching_count': total_matching_count,
        'categories': categories,
        'featured_courses': featured_courses_qs,
        'recommended_courses': recommended_courses,
        'selected_category': category_slug,
        'selected_difficulty': difficulty,
        'selected_duration': duration_filter,
        'selected_sort': sort_option,
        'search_query': search_query,
        'has_active_filters': has_active_filters,
        'base_query_string': base_query_string,
        'enrolled_course_ids': enrolled_course_ids,
        'catalog_json': json.dumps(catalog_items),
    }

    return render(request, 'courses/course_list.html', context)


def course_detail_view(request, slug):
    course = get_object_or_404(
        Course.objects.select_related('category', 'created_by')
        .prefetch_related('modules__lessons', 'quizzes'),
        slug=slug, is_published=True
    )

    is_enrolled = False
    enrollment = None
    completed_lesson_ids = set()
    next_unfinished_lesson = None

    if request.user.is_authenticated:
        enrollment = Enrollment.objects.filter(user=request.user, course=course).first()
        is_enrolled = enrollment is not None
        if is_enrolled:
            completed_lesson_ids = set(
                LessonProgress.objects.filter(user=request.user, course=course, completed=True)
                .values_list('lesson_id', flat=True)
            )

    # Collect modules, lessons, and calculate module progress
    modules_data = []
    all_lessons = []
    total_course_duration_mins = 0

    is_staff_user = request.user.is_authenticated and (request.user.is_staff or getattr(request.user, 'role', '') == 'admin' or request.user.is_superuser)

    for mod in course.modules.order_by('sort_order', 'id'):
        if not mod.is_published and not is_staff_user:
            continue
        mod_lessons_qs = mod.lessons.all()
        if not is_staff_user:
            mod_lessons_qs = mod_lessons_qs.filter(is_published=True)
        mod_lessons = list(mod_lessons_qs.order_by('sort_order', 'id'))
        if not mod_lessons and not is_staff_user:
            continue

        all_lessons.extend(mod_lessons)
        mod_lesson_count = len(mod_lessons)
        mod_duration_mins = sum(l.duration_mins for l in mod_lessons)
        total_course_duration_mins += mod_duration_mins

        mod_completed_count = sum(1 for l in mod_lessons if l.id in completed_lesson_ids)
        mod_progress = round((mod_completed_count / mod_lesson_count * 100), 1) if mod_lesson_count > 0 else 0

        for l in mod_lessons:
            if not next_unfinished_lesson and l.id not in completed_lesson_ids:
                next_unfinished_lesson = l

        modules_data.append({
            'module': mod,
            'lessons': mod_lessons,
            'lesson_count': mod_lesson_count,
            'duration_mins': mod_duration_mins,
            'completed_count': mod_completed_count,
            'progress': mod_progress,
        })

    if not next_unfinished_lesson and all_lessons:
        next_unfinished_lesson = all_lessons[0]

    duration_display = course.duration_hours or round(total_course_duration_mins / 60.0, 1) or 3.0
    enrollment_count = course.enrollments.count()

    # Dynamic Learning Objectives & Requirements by category
    cat_slug = course.category.slug if course.category else ''
    if 'web' in cat_slug:
        learning_objectives = [
            "Identify and analyze common OWASP Top 10 web vulnerabilities.",
            "Inspect HTTP requests, headers, and parameter tampering vectors.",
            "Exploit and remediate SQL injection and Cross-Site Scripting (XSS).",
            "Implement parameterized queries, safe templating, and defensive filters.",
            "Understand authentication flaws, broken access controls, and IDOR.",
        ]
        requirements = [
            "Basic understanding of HTML and web browser fundamentals.",
            "Familiarity with client-server requests (HTTP GET & POST).",
            "No prior hacking or offensive security experience required.",
        ]
        skills_gained = [
            "OWASP Top 10", "SQL Injection Defense", "Cross-Site Scripting (XSS)",
            "Web App Penetration Testing", "Secure Code Review", "Input Sanitization"
        ]
    elif 'network' in cat_slug:
        learning_objectives = [
            "Master TCP/IP layers, ports, protocols, and network packet flow.",
            "Analyze network communications with packet inspection tools.",
            "Understand DNS, ARP, DHCP attacks, and man-in-the-middle prevention.",
            "Configure network firewalls, subnets, and secure routing policies.",
            "Secure HTTP communications using modern SSL/TLS encryption.",
        ]
        requirements = [
            "Basic computer literacy and understanding of internet connectivity.",
            "Curiosity about how data packets travel across global networks.",
        ]
        skills_gained = [
            "TCP/IP Analysis", "Network Packet Capture", "Firewall Configuration",
            "SSL/TLS Encryption", "Port Scanning Defense", "Network Hardening"
        ]
    elif 'linux' in cat_slug or 'system' in cat_slug:
        learning_objectives = [
            "Navigate Linux distributions, filesystem hierarchy, and shell commands.",
            "Manage user accounts, groups, and POSIX file permissions.",
            "Identify privilege escalation misconfigurations and sudo vulnerabilities.",
            "Inspect system logs (/var/log/auth.log, syslog) for intrusion traces.",
            "Harden SSH access, firewall (UFW/iptables), and service daemon configs.",
        ]
        requirements = [
            "Basic computer literacy; terminal access via modern web browser.",
            "No prior Linux system administration experience required.",
        ]
        skills_gained = [
            "Linux Terminal Proficiency", "Privilege Escalation Defense", "SSH Hardening",
            "Syslog & Audit Analysis", "File Permissions (chmod/chown)", "Service Isolation"
        ]
    elif 'defensive' in cat_slug:
        learning_objectives = [
            "Understand security operations center (SOC) triage and incident workflows.",
            "Formulate incident response strategies across detection, containment, and eradication.",
            "Analyze malware behavioral patterns and suspicious network callbacks.",
            "Apply the Cyber Kill Chain and MITRE ATT&CK framework to defensive monitoring.",
        ]
        requirements = [
            "Completion of Security Foundations or basic IT networking knowledge.",
        ]
        skills_gained = [
            "SOC Analysis", "Incident Response", "MITRE ATT&CK Mapping",
            "Threat Hunting", "Log Triage", "Intrusion Detection"
        ]
    else:
        learning_objectives = [
            "Understand the fundamental CIA Triad (Confidentiality, Integrity, Availability).",
            "Classify cyber threat actors, motives, attack surfaces, and attack vectors.",
            "Distinguish between symmetric and asymmetric cryptography essentials.",
            "Evaluate physical, technical, and administrative cybersecurity controls.",
            "Adopt security hygiene best practices for university and corporate networks.",
        ]
        requirements = [
            "Open to all students; no technical prerequisites or coding experience needed.",
            "A modern web browser with internet connectivity.",
        ]
        skills_gained = [
            "CIA Triad", "Threat Modeling", "Risk Management",
            "Cyber Hygiene", "Security Governance", "Cryptography Basics"
        ]

    # Related courses
    related_courses = list(Course.objects.filter(is_published=True).exclude(id=course.id).filter(category=course.category)[:3])
    if len(related_courses) < 3:
        more_related = Course.objects.filter(is_published=True).exclude(id=course.id).exclude(id__in=[c.id for c in related_courses])[:3 - len(related_courses)]
        related_courses.extend(more_related)

    context = {
        'course': course,
        'is_enrolled': is_enrolled,
        'enrollment': enrollment,
        'completed_lesson_ids': completed_lesson_ids,
        'modules_data': modules_data,
        'all_lessons': all_lessons,
        'next_unfinished_lesson': next_unfinished_lesson,
        'duration_display': duration_display,
        'enrollment_count': enrollment_count,
        'learning_objectives': learning_objectives,
        'requirements': requirements,
        'skills_gained': skills_gained,
        'related_courses': related_courses,
        'quizzes': list(course.quizzes.all()),
    }

    return render(request, 'courses/course_detail.html', context)


@login_required
def lesson_view(request, course_slug, lesson_id):
    course = get_object_or_404(Course, slug=course_slug)
    lesson = get_object_or_404(Lesson, id=lesson_id, course=course)

    # Server-side access control: unpublished lessons cannot be viewed by students
    if not lesson.is_published and not request.user.is_staff and not getattr(request.user, 'role', '') == 'admin' and not request.user.is_superuser:
        messages.warning(request, f'Lesson "{lesson.title}" is currently unpublished.')
        return redirect('course_detail', slug=course.slug)

    # Server-side enrollment check
    enrollment = Enrollment.objects.filter(user=request.user, course=course).first()
    if not enrollment and not request.user.is_staff and not request.user.is_platform_admin:
        messages.warning(request, f'Please enroll in "{course.title}" to access lessons.')
        return redirect('course_detail', slug=course.slug)

    # Ensure enrollment exists if staff/admin
    if not enrollment:
        enrollment, _ = Enrollment.objects.get_or_create(user=request.user, course=course)

    # Get or create student's lesson progress
    progress_obj, _ = LessonProgress.objects.get_or_create(
        user=request.user,
        lesson=lesson,
        defaults={'course': course}
    )

    # Fetch course lessons (students only see published lessons)
    lessons_qs = Lesson.objects.filter(course=course).select_related('module')
    if not request.user.is_staff and not getattr(request.user, 'role', '') == 'admin' and not request.user.is_superuser:
        lessons_qs = lessons_qs.filter(is_published=True)
    all_lessons = list(lessons_qs.order_by('module__sort_order', 'sort_order', 'id'))
    
    # Completed lesson IDs for this student
    completed_ids = set(
        LessonProgress.objects.filter(user=request.user, course=course, completed=True).values_list('lesson_id', flat=True)
    )

    # Calculate modules hierarchy for left sidebar
    modules_data = []
    for mod in course.modules.order_by('sort_order', 'id'):
        mod_lessons = [l for l in all_lessons if l.module_id == mod.id]
        if not mod_lessons and not request.user.is_staff:
            continue
        mod_completed = sum(1 for l in mod_lessons if l.id in completed_ids)
        modules_data.append({
            'module': mod,
            'lessons': mod_lessons,
            'lesson_count': len(mod_lessons),
            'completed_count': mod_completed,
            'is_current': mod.id == lesson.module_id,
        })

    # Next & Previous navigation
    current_idx = -1
    for idx, l in enumerate(all_lessons):
        if l.id == lesson.id:
            current_idx = idx
            break

    prev_lesson = all_lessons[current_idx - 1] if current_idx > 0 else None
    next_lesson = all_lessons[current_idx + 1] if current_idx < len(all_lessons) - 1 else None

    # Overall course stats
    total_course_lessons = len(all_lessons)
    completed_lessons_count = len(completed_ids)
    course_progress = float(enrollment.progress)

    # Dynamic Lesson Learning Objectives & Interactive Checkpoint
    title_lower = lesson.title.lower()
    course_title_lower = course.title.lower()

    learning_objectives = lesson.objectives_list if lesson.objectives_list else None
    checkpoint = None
    code_example = None

    # Check if attached quiz has questions for dynamic checkpoint
    if lesson.attached_quiz and lesson.attached_quiz.questions.exists():
        q = lesson.attached_quiz.questions.first()
        opts = list(q.options.all().order_by('sort_order', 'id'))
        letters = ['A', 'B', 'C', 'D']
        checkpoint = {
            'question': q.question,
            'options': [
                {"id": letters[i] if i < len(letters) else str(i + 1), "text": opt.option_text}
                for i, opt in enumerate(opts)
            ],
            'correct_id': next((letters[i] for i, opt in enumerate(opts) if opt.is_correct), "A"),
            'explanation': q.explanation or "Well done! Review the key concepts and summary above."
        }

    # Topic-specific fallbacks for checkpoints, objectives, and code examples
    if 'sql' in title_lower or 'sql' in course_title_lower:
        if not learning_objectives:
            learning_objectives = [
                "Analyze how dynamic query concatenation creates injection vulnerabilities.",
                "Understand in-band, error-based, and blind SQL injection payloads.",
                "Implement parameterized database queries using Django ORM.",
                "Review database permission hardening and least-privilege principles.",
            ]
        if not checkpoint:
            checkpoint = {
                'question': "What is the primary technical cause of SQL Injection vulnerabilities?",
                'options': [
                    {"id": "A", "text": "Using HTTP GET requests instead of HTTP POST"},
                    {"id": "B", "text": "Direct concatenation of untrusted user input into raw SQL queries"},
                    {"id": "C", "text": "Failing to enable SSL/TLS on database connections"},
                    {"id": "D", "text": "Storing database passwords in plain text"},
                ],
                'correct_id': "B",
                'explanation': "SQL Injection occurs when user input is concatenated directly into SQL command strings, causing the SQL interpreter to parse input as executable SQL commands."
            }
        code_example = {
            'title': "SQL Query Defense Demonstration",
            'language': "Python / Django",
            'vulnerable': '# ❌ VULNERABLE: Direct string interpolation into raw SQL\ncursor.execute(f"SELECT * FROM accounts_user WHERE username = \'{user_input}\'")',
            'safe': '# ✅ SECURE: Django ORM automatically parameterizes queries\nuser = User.objects.filter(username=user_input).first()\n\n# Or using parameterized raw SQL:\ncursor.execute("SELECT * FROM accounts_user WHERE username = %s", [user_input])',
            'explanation': "Parameterized queries pass user data as separate parameter values rather than embedding them directly in the query text. The database treats them strictly as literal values, completely neutralizing injection payloads.",
            'solution': "# Defense Rule:\nNever concatenate unvalidated strings into SQL queries. Always use ORM filters or parameterized query placeholders (%s or ?)."
        }
    elif 'xss' in title_lower or 'cross-site' in course_title_lower:
        if not learning_objectives:
            learning_objectives = [
                "Distinguish between Reflected, Stored, and DOM-based Cross-Site Scripting.",
                "Inspect how attackers hijack sessions through cookie theft and DOM access.",
                "Apply contextual HTML output encoding and Content Security Policy (CSP).",
            ]
        if not checkpoint:
            checkpoint = {
                'question': "Which cookie flag prevents client-side JavaScript from reading sensitive session cookies?",
                'options': [
                    {"id": "A", "text": "Secure"},
                    {"id": "B", "text": "HttpOnly"},
                    {"id": "C", "text": "SameSite=Lax"},
                    {"id": "D", "text": "Expires"},
                ],
                'correct_id': "B",
                'explanation': "The HttpOnly flag blocks client-side scripts from accessing cookies via document.cookie, substantially mitigating session hijacking via XSS."
            }
        code_example = {
            'title': "Contextual Output Encoding & Cookie Protection",
            'language': "HTML / Python",
            'vulnerable': '<!-- ❌ VULNERABLE: Rendering raw untrusted HTML without escaping -->\n<div>Welcome, {{ user_input|safe }}</div>',
            'safe': '<!-- ✅ SECURE: Django auto-escapes HTML by default -->\n<div>Welcome, {{ user_input }}</div>\n\n<!-- In settings.py: Protect session cookies -->\nSESSION_COOKIE_HTTPONLY = True\nCSRF_COOKIE_HTTPONLY = True',
            'explanation': "Django templates automatically escape all variable output unless the |safe filter is explicitly applied. In addition, setting SESSION_COOKIE_HTTPONLY prevents script access to tokens.",
            'solution': "# Defense Rule:\nNever mark untrusted user input as |safe in templates. Enable HTTPOnly on session cookies and configure Content-Security-Policy headers."
        }
    elif 'threat' in title_lower or 'landscape' in title_lower:
        if not learning_objectives:
            learning_objectives = [
                "Classify cyber adversaries: Script Kiddies, Hacktivists, Cybercriminals, and APTs.",
                "Understand common attack vectors: Phishing, Credential Stuffing, and Zero-days.",
                "Analyze defensive countermeasures and incident detection posture.",
            ]
        if not checkpoint:
            checkpoint = {
                'question': "What distinguishes an Advanced Persistent Threat (APT) from opportunistic attackers?",
                'options': [
                    {"id": "A", "text": "APTs only use automated port scanning tools"},
                    {"id": "B", "text": "APTs are state-sponsored or well-resourced, targeting specific entities over long periods"},
                    {"id": "C", "text": "APTs only target personal home computers"},
                    {"id": "D", "text": "APTs immediately announce their presence with ransomware notes"},
                ],
                'correct_id': "B",
                'explanation': "APTs have significant financial and technical resources, conducting prolonged, stealthy cyber espionage or sabotage campaigns against specific critical targets."
            }
        code_example = {
            'title': "Threat Detection Log Parsing",
            'language': "Bash / Python",
            'vulnerable': '# Unmonitored auth log with brute-force attempts\n# May 10 20:11:02 server sshd[1204]: Failed password for root from 192.168.1.100 port 44210',
            'safe': '# Fail2ban rule & audit inspection:\nfail2ban-client status sshd\n\n# Python log parser detecting rapid failed logins:\nfailed_attempts = [log for log in logs if "Failed password" in log]',
            'explanation': "Automated intrusion detection systems like Fail2ban or SIEM rules monitor authentication logs in real-time, banning IPs that exhibit brute-force attack patterns.",
            'solution': "# Defense Rule:\nDeploy automated account lockout policies and rate-limiting to neutralize automated brute-force attempts."
        }
    else:  # Defining Cybersecurity / Foundations
        if not learning_objectives:
            learning_objectives = [
                "Master the CIA Triad: Confidentiality, Integrity, and Availability.",
                "Understand defense-in-depth security architecture.",
                "Examine physical, administrative, and technical security controls.",
            ]
        if not checkpoint:
            checkpoint = {
                'question': "Which component of the CIA Triad is directly violated when an attacker alters financial transaction records?",
                'options': [
                    {"id": "A", "text": "Confidentiality"},
                    {"id": "B", "text": "Integrity"},
                    {"id": "C", "text": "Availability"},
                    {"id": "D", "text": "Authenticity"},
                ],
                'correct_id': "B",
                'explanation': "Integrity guarantees that information is accurate, authentic, and protected against unauthorized modification or deletion."
            }
        code_example = {
            'title': "Cryptographic Integrity Verification",
            'language': "Python / hashlib",
            'vulnerable': '# Storing or transmitting data without integrity verification\nwith open("dataset.csv", "rb") as f:\n    data = f.read()',
            'safe': 'import hashlib\n\n# SHA-256 Hash Verification\ndef verify_integrity(data_bytes, expected_hash):\n    calculated = hashlib.sha256(data_bytes).hexdigest()\n    return calculated == expected_hash',
            'explanation': "Cryptographic hashes like SHA-256 provide verifiable proof of integrity. If a single byte of data is altered in transit or storage, the resulting hash changes completely.",
            'solution': "# Defense Rule:\nUse cryptographic checksums (SHA-256) and HMACs to verify message and file integrity before processing."
        }

    # Resources & References
    resources = [
        {"title": "OWASP Top 10 Reference Guide", "url": "https://owasp.org/www-project-top-ten/", "icon": "bi-shield-shaded"},
        {"title": "NIST Cybersecurity Framework", "url": "https://www.nist.gov/cyberframework", "icon": "bi-journal-bookmark"},
        {"title": "CyberLab Practical Lab Reference", "url": "/labs/", "icon": "bi-cpu"},
    ]

    # Attached Activities & Assessments
    attached_quiz = lesson.attached_quiz
    quiz_attempt = None
    if attached_quiz and request.user.is_authenticated:
        quiz_attempt = attached_quiz.attempts.filter(user=request.user).order_by('-started_at').first()

    attached_lab = lesson.attached_lab
    lab_progress = None
    if attached_lab and request.user.is_authenticated:
        lab_progress = attached_lab.user_progress.filter(user=request.user).first()

    context = {
        'course': course,
        'lesson': lesson,
        'modules_data': modules_data,
        'all_lessons': all_lessons,
        'completed_ids': completed_ids,
        'is_completed': progress_obj.completed,
        'is_bookmarked': progress_obj.is_bookmarked,
        'lesson_notes': progress_obj.notes,
        'prev_lesson': prev_lesson,
        'next_lesson': next_lesson,
        'enrollment': enrollment,
        'course_progress': course_progress,
        'completed_lessons_count': completed_lessons_count,
        'total_course_lessons': total_course_lessons,
        'learning_objectives': learning_objectives,
        'checkpoint': checkpoint,
        'code_example': code_example,
        'resources': resources,
        'attached_quiz': attached_quiz,
        'quiz_attempt': quiz_attempt,
        'attached_lab': attached_lab,
        'lab_progress': lab_progress,
    }

    return render(request, 'courses/lesson.html', context)


@login_required
def enroll_course_view(request, slug):
    course = get_object_or_404(Course, slug=slug, is_published=True)
    enrollment, created = Enrollment.objects.get_or_create(user=request.user, course=course)
    if created:
        from progress.activity_service import log_learning_event
        from progress.models import Notification
        log_learning_event(
            user=request.user,
            event_type=Notification.TYPE_ENROLLMENT,
            title=f"Enrolled in {course.title}",
            message=f"You successfully enrolled in {course.title}. Start your cybersecurity journey with module 1!",
            target_url=f"/courses/{course.slug}/"
        )
        messages.success(request, f'Welcome to {course.title}! You are now enrolled. Begin with your first lesson below.')
    else:
        messages.info(request, f'You are already enrolled in {course.title}.')
    return redirect('course_detail', slug=slug)
