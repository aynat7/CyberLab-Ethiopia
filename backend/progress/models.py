from django.db import models
from django.conf import settings
from courses.models import Course, Lesson


class Enrollment(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    progress = models.DecimalField(max_digits=5, decimal_places=2, default=0.00, help_text='Progress percentage (0-100)')
    enrolled_at = models.DateTimeField(auto_now_add=True)
    last_accessed = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'progress_enrollment'
        unique_together = ['user', 'course']
        ordering = ['-last_accessed']

    def __str__(self):
        return f"{self.user.username} enrolled in {self.course.title} ({self.progress}%)"

    def recalculate_progress(self):
        total = self.course.lessons.count()
        if total == 0:
            self.progress = 0.00
        else:
            completed = LessonProgress.objects.filter(
                user=self.user,
                course=self.course,
                completed=True
            ).count()
            self.progress = round((completed / total) * 100, 2)
        self.save()
        return self.progress


class LessonProgress(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='lesson_progress')
    lesson = models.ForeignKey(Lesson, on_delete=models.CASCADE, related_name='user_progress')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lesson_progress')
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(null=True, blank=True)
    notes = models.TextField(blank=True, default='')
    is_bookmarked = models.BooleanField(default=False)

    class Meta:
        db_table = 'progress_lessonprogress'
        unique_together = ['user', 'lesson']

    def __str__(self):
        return f"{self.user.username} - {self.lesson.title} ({'Done' if self.completed else 'Pending'})"


class Achievement(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField()
    icon = models.CharField(max_length=50, default='🏆')
    badge_color = models.CharField(max_length=30, default='#00d4ff')
    criteria = models.CharField(max_length=100, unique=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'progress_achievement'
        ordering = ['id']

    def __str__(self):
        return self.name


class UserAchievement(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='achievements')
    achievement = models.ForeignKey(Achievement, on_delete=models.CASCADE, related_name='awarded_users')
    earned_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'progress_userachievement'
        unique_together = ['user', 'achievement']
        ordering = ['-earned_at']

    def __str__(self):
        return f"{self.user.username} unlocked {self.achievement.name}"


class Feedback(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='submitted_feedback')
    name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'progress_feedback'
        ordering = ['-created_at']

    def __str__(self):
        return f"Feedback from {self.name}: {self.subject}"


class AuditLog(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, related_name='audit_logs')
    action = models.CharField(max_length=100)
    target_type = models.CharField(max_length=50)
    target_id = models.CharField(max_length=100, blank=True, default='')
    description = models.TextField()
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'progress_auditlog'
        ordering = ['-created_at']

    def __str__(self):
        username = self.user.username if self.user else 'System'
        return f"[{self.created_at:%Y-%m-%d %H:%M}] {username} - {self.action}: {self.description[:40]}"


class Notification(models.Model):
    TYPE_COURSE_ANNOUNCEMENT = 'course_announcement'
    TYPE_ENROLLMENT = 'enrollment'
    TYPE_LESSON_COMPLETED = 'lesson_completed'
    TYPE_QUIZ_RESULT = 'quiz_result'
    TYPE_LAB_COMPLETED = 'lab_completed'
    TYPE_ACHIEVEMENT = 'achievement_unlocked'
    TYPE_PLATFORM_ANNOUNCEMENT = 'platform_announcement'

    TYPE_CHOICES = [
        (TYPE_COURSE_ANNOUNCEMENT, 'New Course Announcement'),
        (TYPE_ENROLLMENT, 'Course Enrollment'),
        (TYPE_LESSON_COMPLETED, 'Lesson Completed'),
        (TYPE_QUIZ_RESULT, 'Quiz Assessment Result'),
        (TYPE_LAB_COMPLETED, 'Practical Lab Completed'),
        (TYPE_ACHIEVEMENT, 'Achievement Unlocked'),
        (TYPE_PLATFORM_ANNOUNCEMENT, 'Platform Announcement'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    title = models.CharField(max_length=200)
    message = models.TextField()
    notification_type = models.CharField(max_length=50, choices=TYPE_CHOICES, default=TYPE_PLATFORM_ANNOUNCEMENT)
    target_url = models.CharField(max_length=255, blank=True, default='')
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'progress_notification'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.title} ({'Read' if self.is_read else 'Unread'})"


class StudentActivity(models.Model):
    TYPE_ENROLLMENT = 'course_enrollment'
    TYPE_LESSON = 'lesson_completed'
    TYPE_QUIZ = 'quiz_attempt'
    TYPE_LAB = 'lab_completed'
    TYPE_ACHIEVEMENT = 'achievement_earned'

    TYPE_CHOICES = [
        (TYPE_ENROLLMENT, 'Course Enrollment'),
        (TYPE_LESSON, 'Lesson Completed'),
        (TYPE_QUIZ, 'Quiz Assessment'),
        (TYPE_LAB, 'Practical Lab Completed'),
        (TYPE_ACHIEVEMENT, 'Achievement Earned'),
    ]

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='activities')
    activity_type = models.CharField(max_length=50, choices=TYPE_CHOICES, default=TYPE_LESSON)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, default='')
    target_url = models.CharField(max_length=255, blank=True, default='')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'progress_activity'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username} - {self.get_activity_type_display()}: {self.title}"


class SearchHistory(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='search_history')
    query = models.CharField(max_length=200)
    category = models.CharField(max_length=50, blank=True, default='all')
    results_count = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'progress_searchhistory'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.user.username}: {self.query} ({self.created_at:%Y-%m-%d %H:%M})"
