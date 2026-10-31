from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import Quiz, QuizAttempt, Question, AnswerOption
from progress.models import Enrollment


def quiz_detail_view(request, quiz_id):
    quiz = get_object_or_404(Quiz.objects.prefetch_related('questions__options'), id=quiz_id)

    # Previous attempts
    user_attempts = []
    can_attempt = True
    if request.user.is_authenticated:
        user_attempts = QuizAttempt.objects.filter(user=request.user, quiz=quiz).order_by('-started_at')
        if user_attempts.count() >= quiz.max_attempts:
            can_attempt = False

    return render(request, 'quizzes/quiz_detail.html', {
        'quiz': quiz,
        'user_attempts': user_attempts,
        'can_attempt': can_attempt,
    })


@login_required
def take_quiz_view(request, quiz_id):
    quiz = get_object_or_404(Quiz.objects.prefetch_related('questions__options'), id=quiz_id)

    # Check attempt limit
    attempts_count = QuizAttempt.objects.filter(user=request.user, quiz=quiz).count()
    if attempts_count >= quiz.max_attempts:
        messages.error(request, 'You have reached the maximum number of attempts for this quiz.')
        return redirect('quiz_detail', quiz_id=quiz.id)

    if request.method == 'POST':
        total_points = 0
        earned_points = 0
        detailed_results = []

        questions = quiz.questions.all().prefetch_related('options')
        for q in questions:
            total_points += q.points
            selected_option_id = request.POST.get(f'question_{q.id}')

            correct_option = q.options.filter(is_correct=True).first()
            selected_option = None
            is_q_correct = False

            if selected_option_id:
                try:
                    selected_option = q.options.get(id=int(selected_option_id))
                    if selected_option.is_correct:
                        earned_points += q.points
                        is_q_correct = True
                except (ValueError, AnswerOption.DoesNotExist):
                    pass

            detailed_results.append({
                'question': q,
                'selected_option': selected_option,
                'correct_option': correct_option,
                'is_correct': is_q_correct,
            })

        score_percent = round((earned_points / total_points * 100), 2) if total_points > 0 else 0.00
        passed = score_percent >= quiz.passing_score

        # Save Attempt
        attempt = QuizAttempt.objects.create(
            user=request.user,
            quiz=quiz,
            score=score_percent,
            max_score=100.00,
            passed=passed,
            completed_at=timezone.now()
        )

        return render(request, 'quizzes/quiz_result.html', {
            'quiz': quiz,
            'attempt': attempt,
            'detailed_results': detailed_results,
            'passed': passed,
            'score_percent': score_percent,
        })

    return render(request, 'quizzes/take_quiz.html', {'quiz': quiz})
