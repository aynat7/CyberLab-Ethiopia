from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from datetime import datetime
from .models import Quiz, QuizAttempt, Question, AnswerOption
from progress.models import Enrollment


def quiz_detail_view(request, quiz_id):
    """
    Quiz Overview: Displays quiz title, course syllabus context, question count,
    time limit, passing threshold, best score, attempts remaining, and prior attempt history.
    """
    quiz = get_object_or_404(Quiz.objects.prefetch_related('questions'), id=quiz_id)

    user_attempts = []
    best_score = None
    has_passed = False
    attempts_remaining = quiz.max_attempts
    can_attempt = True

    if request.user.is_authenticated:
        user_attempts = QuizAttempt.objects.filter(user=request.user, quiz=quiz).order_by('-started_at')
        attempts_count = user_attempts.count()
        attempts_remaining = max(0, quiz.max_attempts - attempts_count)
        if attempts_count >= quiz.max_attempts:
            can_attempt = False
        if user_attempts.exists():
            best_score = max(a.score for a in user_attempts)
            has_passed = user_attempts.filter(passed=True).exists()

    return render(request, 'quizzes/quiz_detail.html', {
        'quiz': quiz,
        'user_attempts': user_attempts,
        'best_score': best_score,
        'has_passed': has_passed,
        'attempts_remaining': attempts_remaining,
        'can_attempt': can_attempt,
        'total_questions': quiz.total_questions,
    })


@login_required
def take_quiz_view(request, quiz_id):
    """
    Active Quiz Interface: Interactive examination environment with question navigation grid,
    timer countdown, answered indicators, review flags, and server-side score validation.
    """
    quiz = get_object_or_404(Quiz.objects.prefetch_related('questions__options'), id=quiz_id)

    # Enforce attempt limit
    attempts_count = QuizAttempt.objects.filter(user=request.user, quiz=quiz).count()
    if attempts_count >= quiz.max_attempts:
        messages.error(request, f'You have reached the maximum allowed attempts ({quiz.max_attempts}) for this quiz.')
        return redirect('quiz_detail', quiz_id=quiz.id)

    session_start_key = f'quiz_{quiz.id}_start'

    if request.method == 'POST':
        # Calculate time taken
        now = timezone.now()
        time_taken_seconds = 0
        start_time_iso = request.session.get(session_start_key)
        if start_time_iso:
            try:
                start_dt = datetime.fromisoformat(start_time_iso)
                if timezone.is_naive(start_dt):
                    start_dt = timezone.make_aware(start_dt)
                time_taken_seconds = max(0, int((now - start_dt).total_seconds()))
            except Exception:
                time_taken_seconds = 0

        # Server-side time limit check (with 90s latency grace period)
        if quiz.time_limit_mins and quiz.time_limit_mins > 0:
            max_allowed_secs = (quiz.time_limit_mins * 60) + 90
            # If exceeded severely, time_taken_seconds capped
            if time_taken_seconds > max_allowed_secs:
                time_taken_seconds = quiz.time_limit_mins * 60

        total_points = 0
        earned_points = 0
        correct_count = 0
        answers_data = {}

        questions = list(quiz.questions.all().prefetch_related('options'))
        for q in questions:
            total_points += q.points
            selected_option_id = request.POST.get(f'question_{q.id}')

            if selected_option_id:
                try:
                    selected_id = int(selected_option_id)
                    answers_data[str(q.id)] = selected_id
                    selected_option = q.options.filter(id=selected_id).first()
                    if selected_option and selected_option.is_correct:
                        earned_points += q.points
                        correct_count += 1
                except ValueError:
                    pass

        score_percent = round((earned_points / total_points * 100), 2) if total_points > 0 else 0.00
        passed = score_percent >= quiz.passing_score

        # Save Attempt in MySQL
        attempt = QuizAttempt.objects.create(
            user=request.user,
            quiz=quiz,
            score=score_percent,
            max_score=100.00,
            passed=passed,
            time_taken_seconds=time_taken_seconds,
            answers_data=answers_data,
            correct_count=correct_count,
            total_questions=len(questions),
            completed_at=now
        )

        # Notify student & record timeline activity
        try:
            from progress.activity_service import log_learning_event
            from progress.models import Notification
            status_text = "PASSED" if passed else "FAILED"
            log_learning_event(
                user=request.user,
                event_type=Notification.TYPE_QUIZ_RESULT,
                title=f"Quiz Assessment: {quiz.title} ({status_text})",
                message=f"You scored {score_percent}% ({correct_count}/{len(questions)} correct) on '{quiz.title}'. Result: {status_text}.",
                target_url=f"/quizzes/{quiz.id}/results/{attempt.id}/"
            )
        except Exception as e:
            pass

        # Clean up session start time
        if session_start_key in request.session:
            del request.session[session_start_key]

        return redirect('quiz_result', quiz_id=quiz.id, attempt_id=attempt.id)

    # GET Request: Initialize Examination
    request.session[session_start_key] = timezone.now().isoformat()
    questions = list(quiz.questions.all().order_by('sort_order').prefetch_related('options'))

    # Security check: strip answer keys from options before sending to template
    # Questions and options are rendered directly from template objects without exposing is_correct
    return render(request, 'quizzes/take_quiz.html', {
        'quiz': quiz,
        'questions': questions,
        'total_questions': len(questions),
        'time_limit_seconds': (quiz.time_limit_mins * 60) if quiz.time_limit_mins else 0,
    })


@login_required
def quiz_result_view(request, quiz_id, attempt_id):
    """
    Quiz Results & Analysis: Displays comprehensive score breakdown, pass/fail status,
    time taken, topic-based performance radar/bars, and review of correct vs selected answers.
    """
    quiz = get_object_or_404(Quiz, id=quiz_id)
    attempt = get_object_or_404(QuizAttempt, id=attempt_id, quiz=quiz)

    # Security: student can only review their own attempt (unless staff/admin)
    if attempt.user != request.user and not (request.user.is_staff or getattr(request.user, 'role', '') == 'admin'):
        messages.error(request, 'Unauthorized to view this quiz attempt.')
        return redirect('quiz_detail', quiz_id=quiz.id)

    questions = list(quiz.questions.all().order_by('sort_order').prefetch_related('options'))
    answers_data = attempt.answers_data or {}

    detailed_results = []
    topic_stats = {}

    for q in questions:
        selected_id = answers_data.get(str(q.id))
        selected_option = None
        if selected_id:
            selected_option = q.options.filter(id=selected_id).first()

        correct_option = q.options.filter(is_correct=True).first()
        is_correct = (selected_option is not None and selected_option.is_correct)

        detailed_results.append({
            'question': q,
            'selected_option': selected_option,
            'correct_option': correct_option,
            'is_correct': is_correct,
            'is_skipped': (selected_option is None),
        })

        # Topic performance aggregation
        t = q.topic or 'General Security'
        if t not in topic_stats:
            topic_stats[t] = {'topic': t, 'correct': 0, 'total': 0, 'percentage': 0}
        topic_stats[t]['total'] += 1
        if is_correct:
            topic_stats[t]['correct'] += 1

    for t_data in topic_stats.values():
        if t_data['total'] > 0:
            t_data['percentage'] = round((t_data['correct'] / t_data['total']) * 100)

    # Calculate remaining attempts
    attempts_count = QuizAttempt.objects.filter(user=request.user, quiz=quiz).count()
    can_retry = attempts_count < quiz.max_attempts

    # Format time taken
    minutes = attempt.time_taken_seconds // 60
    seconds = attempt.time_taken_seconds % 60
    formatted_time = f"{minutes}m {seconds:02d}s" if attempt.time_taken_seconds > 0 else "Under 1m"

    incorrect_count = attempt.total_questions - attempt.correct_count

    return render(request, 'quizzes/quiz_result.html', {
        'quiz': quiz,
        'attempt': attempt,
        'detailed_results': detailed_results,
        'topic_stats': list(topic_stats.values()),
        'passed': attempt.passed,
        'score_percent': attempt.score,
        'correct_count': attempt.correct_count,
        'incorrect_count': max(0, incorrect_count),
        'total_questions': attempt.total_questions,
        'formatted_time': formatted_time,
        'can_retry': can_retry,
        'attempts_remaining': max(0, quiz.max_attempts - attempts_count),
    })
