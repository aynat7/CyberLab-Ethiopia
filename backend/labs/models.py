from django.db import models
from django.conf import settings
from courses.models import Course


class Lab(models.Model):
    DIFFICULTY_BEGINNER = 'beginner'
    DIFFICULTY_INTERMEDIATE = 'intermediate'
    DIFFICULTY_ADVANCED = 'advanced'
    DIFFICULTY_CHOICES = [
        (DIFFICULTY_BEGINNER, 'Beginner'),
        (DIFFICULTY_INTERMEDIATE, 'Intermediate'),
        (DIFFICULTY_ADVANCED, 'Advanced'),
    ]

    CATEGORY_CHOICES = [
        ('SQL Injection Awareness', 'SQL Injection Awareness'),
        ('Cross-Site Scripting (XSS)', 'Cross-Site Scripting (XSS)'),
        ('Authentication Security', 'Authentication Security'),
        ('IDOR and Access Control', 'IDOR and Access Control'),
        ('HTTP Security Headers', 'HTTP Security Headers'),
        ('Password Security', 'Password Security'),
        ('Network Security Fundamentals', 'Network Security Fundamentals'),
        ('Linux Security', 'Linux Security'),
    ]

    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, blank=True, related_name='labs')
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True)
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES, default='SQL Injection Awareness')
    description = models.TextField()
    scenario = models.TextField(blank=True, help_text='Detailed scenario description')
    objectives = models.TextField(help_text='Semicolon-separated objectives (e.g. Obj 1; Obj 2)')
    required_knowledge = models.TextField(blank=True, help_text='Required tools and knowledge')
    instructions = models.TextField(blank=True, help_text='Step-by-step exercise guide')
    hints = models.TextField(blank=True, help_text='Semicolon-separated hints')
    completion_criteria = models.TextField(blank=True, help_text='Criteria to complete lab')
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, default=DIFFICULTY_INTERMEDIATE)
    lab_type = models.CharField(max_length=50, default='simulation', help_text='simulation, terminal, reference, hands-on')
    estimated_time = models.PositiveIntegerField(default=25, help_text='Duration in minutes')
    points = models.PositiveIntegerField(default=100)
    is_published = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'labs_lab'
        ordering = ['sort_order', 'id']

    def __str__(self):
        return self.title

    @property
    def objectives_list(self):
        if not self.objectives:
            return []
        return [obj.strip() for obj in self.objectives.split(';') if obj.strip()]

    @property
    def hints_list(self):
        if not self.hints:
            return []
        return [h.strip() for h in self.hints.split(';') if h.strip()]


class LabTask(models.Model):
    lab = models.ForeignKey(Lab, on_delete=models.CASCADE, related_name='tasks')
    task_number = models.PositiveIntegerField(default=1)
    title = models.CharField(max_length=200)
    description = models.TextField()
    hint = models.TextField(blank=True)
    expected_answer = models.CharField(max_length=255, help_text='Flag or expected answer (e.g. FLAG{...})')
    points = models.PositiveIntegerField(default=25)

    class Meta:
        db_table = 'labs_task'
        ordering = ['task_number', 'id']

    def __str__(self):
        return f"{self.lab.title} - Task {self.task_number}: {self.title}"


class LabProgress(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='lab_progress')
    lab = models.ForeignKey(Lab, on_delete=models.CASCADE, related_name='user_progress')
    completed = models.BooleanField(default=False)
    score = models.PositiveIntegerField(default=0)
    attempts = models.PositiveIntegerField(default=1)
    completed_at = models.DateTimeField(null=True, blank=True)
    last_attempt = models.DateTimeField(auto_now=True)
    completed_tasks = models.JSONField(default=list, blank=True)
    revealed_hints = models.JSONField(default=list, blank=True)
    history = models.JSONField(default=list, blank=True)

    class Meta:
        db_table = 'labs_progress'
        unique_together = ['user', 'lab']

    def __str__(self):
        return f"{self.user.username} - {self.lab.title} ({'Completed' if self.completed else 'In Progress'})"
