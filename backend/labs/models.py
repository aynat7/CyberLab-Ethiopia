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

    course = models.ForeignKey(Course, on_delete=models.SET_NULL, null=True, blank=True, related_name='labs')
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True)
    description = models.TextField()
    objectives = models.TextField(help_text='Semicolon-separated objectives (e.g. Obj 1; Obj 2)')
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, default=DIFFICULTY_INTERMEDIATE)
    lab_type = models.CharField(max_length=50, default='simulation', help_text='simulation, reference, hands-on')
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


class LabProgress(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='lab_progress')
    lab = models.ForeignKey(Lab, on_delete=models.CASCADE, related_name='user_progress')
    completed = models.BooleanField(default=False)
    score = models.PositiveIntegerField(default=0)
    attempts = models.PositiveIntegerField(default=1)
    completed_at = models.DateTimeField(null=True, blank=True)
    last_attempt = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'labs_progress'
        unique_together = ['user', 'lab']

    def __str__(self):
        return f"{self.user.username} - {self.lab.title} ({'Completed' if self.completed else 'In Progress'})"
