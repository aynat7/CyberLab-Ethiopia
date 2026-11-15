from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_STUDENT = 'student'
    ROLE_ADMIN = 'admin'
    ROLE_CHOICES = [
        (ROLE_STUDENT, 'Student'),
        (ROLE_ADMIN, 'Administrator'),
    ]

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default=ROLE_STUDENT,
        help_text='Designates role-based access level for CyberLab platform.'
    )
    university = models.CharField(
        max_length=150,
        blank=True,
        null=True,
        help_text='e.g., Addis Ababa University, Jimma University, etc.'
    )
    bio = models.TextField(blank=True, null=True)
    avatar = models.FileField(upload_to='avatars/', null=True, blank=True)
    learning_goals = models.TextField(blank=True, default='')
    phone = models.CharField(max_length=30, blank=True, default='')
    github_profile = models.CharField(max_length=150, blank=True, default='')
    linkedin_profile = models.CharField(max_length=150, blank=True, default='')
    notification_preferences = models.JSONField(default=dict, blank=True)
    privacy_settings = models.JSONField(default=dict, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'accounts_user'
        ordering = ['-date_joined']

    @property
    def is_student(self):
        return self.role == self.ROLE_STUDENT

    @property
    def is_platform_admin(self):
        return self.role == self.ROLE_ADMIN or self.is_superuser

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"
