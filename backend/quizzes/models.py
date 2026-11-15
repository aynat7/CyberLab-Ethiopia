from django.db import models
from django.conf import settings
from courses.models import Course


class Quiz(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='quizzes')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    passing_score = models.PositiveIntegerField(default=70, help_text='Percentage needed to pass (e.g. 70%)')
    time_limit_mins = models.PositiveIntegerField(default=15, null=True, blank=True)
    max_attempts = models.PositiveIntegerField(default=3)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'quizzes_quiz'
        verbose_name_plural = 'Quizzes'

    def __str__(self):
        return f"{self.course.title} - {self.title}"

    @property
    def total_questions(self):
        return self.questions.count()

    def get_user_attempts(self, user):
        if not user or not user.is_authenticated:
            return QuizAttempt.objects.none()
        return self.attempts.filter(user=user).order_by('-started_at')

    def get_best_score(self, user):
        attempts = self.get_user_attempts(user)
        if not attempts.exists():
            return None
        return max(a.score for a in attempts)

    def has_user_passed(self, user):
        attempts = self.get_user_attempts(user)
        return attempts.filter(passed=True).exists()


class Question(models.Model):
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='questions')
    question = models.TextField()
    topic = models.CharField(max_length=100, default='Cybersecurity Core', blank=True)
    explanation = models.TextField(blank=True, null=True, help_text='Shown after quiz submission.')
    points = models.PositiveIntegerField(default=1)
    sort_order = models.PositiveIntegerField(default=1)

    class Meta:
        db_table = 'quizzes_question'
        ordering = ['sort_order', 'id']

    def __str__(self):
        return self.question[:80]


class AnswerOption(models.Model):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name='options')
    option_text = models.CharField(max_length=300)
    is_correct = models.BooleanField(default=False)
    sort_order = models.PositiveIntegerField(default=1)

    class Meta:
        db_table = 'quizzes_answeroption'
        ordering = ['sort_order', 'id']

    def __str__(self):
        return f"{self.option_text} ({'Correct' if self.is_correct else 'Incorrect'})"


class QuizAttempt(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='quiz_attempts')
    quiz = models.ForeignKey(Quiz, on_delete=models.CASCADE, related_name='attempts')
    score = models.DecimalField(max_digits=5, decimal_places=2, help_text='Score as a percentage (0-100)')
    max_score = models.DecimalField(max_digits=5, decimal_places=2, default=100.00)
    passed = models.BooleanField(default=False)
    time_taken_seconds = models.PositiveIntegerField(default=0)
    answers_data = models.JSONField(default=dict, blank=True)
    correct_count = models.PositiveIntegerField(default=0)
    total_questions = models.PositiveIntegerField(default=0)
    started_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = 'quizzes_attempt'
        ordering = ['-started_at']

    def __str__(self):
        return f"{self.user.username} - {self.quiz.title} ({self.score}%)"
