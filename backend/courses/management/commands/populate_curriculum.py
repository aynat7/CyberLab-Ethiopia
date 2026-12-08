"""
Django Management Command: populate_curriculum
Populates the database with the complete 6-course cybersecurity curriculum,
including modules, lessons with real educational content, attached labs,
and course quizzes with knowledge-check questions.
"""

from django.core.management.base import BaseCommand
from django.db import transaction

from courses.models import Category, Course, Module, Lesson
from quizzes.models import Quiz, Question, AnswerOption
from labs.models import Lab

from courses.curriculum_data_part1 import COURSE_1_DATA, COURSE_2_DATA
from courses.curriculum_data_part2 import COURSE_3_DATA, COURSE_4_DATA
from courses.curriculum_data_part3 import COURSE_5_DATA, COURSE_6_DATA


CATEGORIES_DEF = [
    {
        'slug': 'security-foundations',
        'name': 'Security Foundations',
        'icon': 'bi-shield-check',
        'description': 'Core cybersecurity principles, threat modeling, and foundational defense concepts.'
    },
    {
        'slug': 'network-security',
        'name': 'Network Security',
        'icon': 'bi-hdd-network',
        'description': 'Computer networking protocols, packet inspection, firewalls, and perimeter defenses.'
    },
    {
        'slug': 'linux-and-system-security',
        'name': 'Linux and System Security',
        'icon': 'bi-terminal',
        'description': 'Linux system administration, shell scripting, permission models, and OS hardening.'
    },
    {
        'slug': 'web-application-security',
        'name': 'Web Application Security',
        'icon': 'bi-globe2',
        'description': 'OWASP Top 10 web vulnerabilities, secure software engineering, and defensive controls.'
    },
    {
        'slug': 'defensive-security',
        'name': 'Defensive Security',
        'icon': 'bi-shield-lock',
        'description': 'Ethical assessment, penetration testing methodologies, vulnerability triage, and incident response.'
    },
]

ALL_COURSES = [
    COURSE_1_DATA,
    COURSE_2_DATA,
    COURSE_3_DATA,
    COURSE_4_DATA,
    COURSE_5_DATA,
    COURSE_6_DATA,
]


class Command(BaseCommand):
    help = 'Populates CyberLab Ethiopia with the full 6-course Cybersecurity Curriculum'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS("Starting CyberLab Ethiopia curriculum population..."))

        stats = {
            'categories': 0,
            'courses': 0,
            'modules': 0,
            'lessons': 0,
            'quizzes': 0,
            'questions': 0,
            'labs_linked': 0,
        }

        with transaction.atomic():
            # 1. Seed or update Categories safely
            category_map = {}
            for cat_data in CATEGORIES_DEF:
                cat = Category.objects.filter(name=cat_data['name']).first()
                if not cat:
                    cat = Category.objects.filter(slug=cat_data['slug']).first()
                if cat:
                    cat.icon = cat_data['icon']
                    cat.description = cat_data['description']
                    cat.save()
                else:
                    cat = Category.objects.create(
                        name=cat_data['name'],
                        slug=cat_data['slug'],
                        icon=cat_data['icon'],
                        description=cat_data['description'],
                    )
                category_map[cat_data['slug']] = cat
                category_map[cat.slug] = cat
                category_map[cat_data['name'].lower()] = cat
                stats['categories'] += 1

            self.stdout.write(f"Categories verified: {stats['categories']}")

            # 2. Iterate through each course
            for course_idx, cdata in enumerate(ALL_COURSES, start=1):
                category = category_map.get(cdata.get('category_slug'))
                course = Course.objects.filter(slug=cdata['slug']).first()
                if not course:
                    course = Course.objects.filter(title=cdata['title']).first()

                course_defaults = {
                    'title': cdata['title'],
                    'slug': cdata['slug'],
                    'category': category,
                    'difficulty': cdata.get('difficulty', 'beginner'),
                    'duration_hours': cdata.get('duration_hours', 10.0),
                    'short_desc': cdata.get('short_desc', ''),
                    'description': cdata.get('description', ''),
                    'is_published': True,
                    'sort_order': course_idx,
                }

                if course:
                    for k, v in course_defaults.items():
                        setattr(course, k, v)
                    course.save()
                    action = "Updated"
                else:
                    course = Course.objects.create(**course_defaults)
                    action = "Created"

                stats['courses'] += 1
                self.stdout.write(f"[{action}] Course: {course.title} (Order: {course_idx})")

                # Create or update Course Assessment Quiz
                quiz_title = f"{course.title} - Knowledge Assessment"
                quiz = Quiz.objects.filter(course=course, title=quiz_title).first()
                if not quiz:
                    quiz = Quiz.objects.filter(course=course).first()
                
                if quiz:
                    quiz.title = quiz_title
                    quiz.description = f"Comprehensive knowledge evaluation covering core modules of {course.title}."
                    quiz.passing_score = 70
                    quiz.time_limit_mins = 20
                    quiz.max_attempts = 5
                    quiz.save()
                else:
                    quiz = Quiz.objects.create(
                        course=course,
                        title=quiz_title,
                        description=f"Comprehensive knowledge evaluation covering core modules of {course.title}.",
                        passing_score=70,
                        time_limit_mins=20,
                        max_attempts=5,
                    )
                stats['quizzes'] += 1

                # 3. Iterate Modules
                modules_data = cdata.get('modules', [])
                for mod_data in modules_data:
                    module = Module.objects.filter(course=course, title=mod_data['title']).first()
                    if module:
                        module.description = mod_data.get('description', '')
                        module.sort_order = mod_data.get('sort_order', 1)
                        module.is_published = True
                        module.save()
                    else:
                        module = Module.objects.create(
                            course=course,
                            title=mod_data['title'],
                            description=mod_data.get('description', ''),
                            sort_order=mod_data.get('sort_order', 1),
                            is_published=True,
                        )
                    stats['modules'] += 1

                    # 4. Iterate Lessons
                    lessons_data = mod_data.get('lessons', [])
                    for lesson_idx, ldata in enumerate(lessons_data, start=1):
                        # Build full rich HTML content
                        content_sections = []
                        if ldata.get('section_intro'):
                            content_sections.append(
                                f"<div class=\"lesson-section intro-section mb-6\">\n"
                                f"  <h3 class=\"text-lg font-semibold text-cyan-400 mb-2\">1. Introduction</h3>\n"
                                f"  <p class=\"text-slate-300 leading-relaxed\">{ldata['section_intro']}</p>\n"
                                f"</div>"
                            )

                        if ldata.get('learning_objectives'):
                            objs_html = "".join(
                                f"    <li class=\"flex items-start gap-2 mb-1\">"
                                f"<span class=\"text-cyan-400\">✓</span>"
                                f"<span>{obj.strip()}</span></li>\n"
                                for obj in ldata['learning_objectives'].strip().split('\n') if obj.strip()
                            )
                            content_sections.append(
                                f"<div class=\"lesson-section objectives-section mb-6 p-4 rounded-lg bg-slate-800/60 border border-slate-700/60\">\n"
                                f"  <h3 class=\"text-lg font-semibold text-cyan-400 mb-2\">2. Learning Objectives</h3>\n"
                                f"  <ul class=\"list-none text-slate-300 text-sm space-y-1\">\n{objs_html}  </ul>\n"
                                f"</div>"
                            )

                        if ldata.get('section_explanation'):
                            content_sections.append(
                                f"<div class=\"lesson-section explanation-section mb-6 prose prose-invert max-w-none text-slate-300\">\n"
                                f"  <h3 class=\"text-lg font-semibold text-cyan-400 mb-2\">3. Technical Explanation</h3>\n"
                                f"  {ldata['section_explanation']}\n"
                                f"</div>"
                            )

                        if ldata.get('section_examples'):
                            content_sections.append(
                                f"<div class=\"lesson-section examples-section mb-6\">\n"
                                f"  <h3 class=\"text-lg font-semibold text-cyan-400 mb-2\">4. Practical Examples & Code</h3>\n"
                                f"  <div class=\"bg-slate-900 rounded-lg p-3 border border-slate-700 overflow-x-auto\">\n"
                                f"    {ldata['section_examples']}\n"
                                f"  </div>\n"
                                f"</div>"
                            )

                        if ldata.get('section_demonstration'):
                            content_sections.append(
                                f"<div class=\"lesson-section demonstration-section mb-6 p-4 rounded-lg bg-slate-800/40 border border-slate-700/60\">\n"
                                f"  <h3 class=\"text-lg font-semibold text-blue-400 mb-2\">5. Practical Demonstration</h3>\n"
                                f"  <div class=\"text-slate-300 text-sm leading-relaxed\">\n"
                                f"    {ldata['section_demonstration']}\n"
                                f"  </div>\n"
                                f"</div>"
                            )

                        if ldata.get('section_common_mistakes'):
                            content_sections.append(
                                f"<div class=\"lesson-section mistakes-section mb-6 p-4 rounded-lg bg-red-950/20 border border-red-800/40\">\n"
                                f"  <h3 class=\"text-lg font-semibold text-red-400 mb-2\">6. Common Pitfalls to Avoid</h3>\n"
                                f"  <div class=\"text-slate-300 text-sm\">\n"
                                f"    {ldata['section_common_mistakes']}\n"
                                f"  </div>\n"
                                f"</div>"
                            )

                        if ldata.get('section_best_practices'):
                            content_sections.append(
                                f"<div class=\"lesson-section best-practices-section mb-6 p-4 rounded-lg bg-emerald-950/20 border border-emerald-800/40\">\n"
                                f"  <h3 class=\"text-lg font-semibold text-emerald-400 mb-2\">7. Security Best Practices</h3>\n"
                                f"  <div class=\"text-slate-300 text-sm\">\n"
                                f"    {ldata['section_best_practices']}\n"
                                f"  </div>\n"
                                f"</div>"
                            )

                        if ldata.get('section_summary'):
                            content_sections.append(
                                f"<div class=\"lesson-section summary-section mb-6 p-4 rounded-lg bg-slate-800/60 border border-slate-700\">\n"
                                f"  <h3 class=\"text-lg font-semibold text-cyan-400 mb-2\">8. Summary & Key Takeaways</h3>\n"
                                f"  <p class=\"text-slate-300 text-sm leading-relaxed\">{ldata['section_summary']}</p>\n"
                                f"</div>"
                            )

                        if ldata.get('section_further_reading'):
                            content_sections.append(
                                f"<div class=\"lesson-section reading-section mb-6\">\n"
                                f"  <h3 class=\"text-lg font-semibold text-blue-400 mb-2\">9. Further Reading & References</h3>\n"
                                f"  <div class=\"text-slate-400 text-sm\">\n"
                                f"    {ldata['section_further_reading']}\n"
                                f"  </div>\n"
                                f"</div>"
                            )

                        full_content_html = "\n\n".join(content_sections)

                        # Check for attached lab
                        attached_lab = None
                        if ldata.get('attached_lab_slug'):
                            attached_lab = Lab.objects.filter(slug=ldata['attached_lab_slug']).first()
                            if attached_lab:
                                stats['labs_linked'] += 1

                        # Determine lesson type
                        l_type = ldata.get('type', Lesson.TYPE_TEXT)
                        if attached_lab and l_type == Lesson.TYPE_TEXT:
                            l_type = Lesson.TYPE_INTERACTIVE

                        lesson_defaults = {
                            'short_desc': ldata.get('short_desc', ''),
                            'difficulty': ldata.get('difficulty', course.difficulty),
                            'duration_mins': ldata.get('duration_mins', 25),
                            'sort_order': lesson_idx,
                            'type': l_type,
                            'is_published': True,
                            'content': full_content_html,
                            'learning_objectives': ldata.get('learning_objectives', ''),
                            'section_intro': ldata.get('section_intro', ''),
                            'section_explanation': ldata.get('section_explanation', ''),
                            'section_examples': ldata.get('section_examples', ''),
                            'section_demonstration': ldata.get('section_demonstration', ''),
                            'section_common_mistakes': ldata.get('section_common_mistakes', ''),
                            'section_best_practices': ldata.get('section_best_practices', ''),
                            'section_summary': ldata.get('section_summary', ''),
                            'section_further_reading': ldata.get('section_further_reading', ''),
                            'attached_lab': attached_lab,
                            'attached_quiz': quiz,
                        }

                        lesson = Lesson.objects.filter(course=course, module=module, title=ldata['title']).first()
                        if lesson:
                            for k, v in lesson_defaults.items():
                                setattr(lesson, k, v)
                            lesson.save()
                        else:
                            lesson = Lesson.objects.create(
                                course=course,
                                module=module,
                                title=ldata['title'],
                                **lesson_defaults
                            )
                        stats['lessons'] += 1

                        # Check if lesson has a quiz question
                        q_data = ldata.get('quiz_question')
                        if q_data and quiz:
                            q_text = q_data['text']
                            question = Question.objects.filter(quiz=quiz, question=q_text).first()
                            if question:
                                question.topic = module.title[:100]
                                question.explanation = q_data.get('explanation', '')
                                question.points = 1
                                question.save()
                            else:
                                question = Question.objects.create(
                                    quiz=quiz,
                                    question=q_text,
                                    topic=module.title[:100],
                                    explanation=q_data.get('explanation', ''),
                                    points=1,
                                    sort_order=stats['questions'] + 1,
                                )
                                stats['questions'] += 1

                            # Create or update answer options
                            options = q_data.get('options', [])
                            correct_idx = q_data.get('correct_idx', 0)
                            for opt_idx, opt_text in enumerate(options):
                                opt = AnswerOption.objects.filter(question=question, option_text=opt_text).first()
                                if opt:
                                    opt.is_correct = (opt_idx == correct_idx)
                                    opt.sort_order = opt_idx + 1
                                    opt.save()
                                else:
                                    AnswerOption.objects.create(
                                        question=question,
                                        option_text=opt_text,
                                        is_correct=(opt_idx == correct_idx),
                                        sort_order=opt_idx + 1,
                                    )

            # Move any old legacy courses to sort_order >= 10 so our 6 main courses lead the catalog
            legacy_courses = Course.objects.exclude(slug__in=[c['slug'] for c in ALL_COURSES])
            for idx, old_course in enumerate(legacy_courses, start=10):
                if old_course.sort_order < 10:
                    old_course.sort_order = idx
                    old_course.save()

        self.stdout.write(self.style.SUCCESS("\n" + "=" * 60))
        self.stdout.write(self.style.SUCCESS("CyberLab Ethiopia Curriculum Successfully Populated!"))
        self.stdout.write(self.style.SUCCESS("=" * 60))
        self.stdout.write(f"Categories Created / Verified : {stats['categories']}")
        self.stdout.write(f"Courses Populated            : {stats['courses']}")
        self.stdout.write(f"Modules Created              : {stats['modules']}")
        self.stdout.write(f"Lessons Written & Published  : {stats['lessons']}")
        self.stdout.write(f"Quizzes Configured           : {stats['quizzes']}")
        self.stdout.write(f"Knowledge Check Questions    : {stats['questions']}")
        self.stdout.write(f"Practical Labs Linked        : {stats['labs_linked']}")
        self.stdout.write(self.style.SUCCESS("=" * 60))
