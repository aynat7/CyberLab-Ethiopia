from django.db import models
from django.conf import settings
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(max_length=120, unique=True, blank=True)
    icon = models.CharField(max_length=50, default='bi-shield-check')
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'courses_category'
        verbose_name_plural = 'Categories'
        ordering = ['name']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Course(models.Model):
    DIFFICULTY_BEGINNER = 'beginner'
    DIFFICULTY_INTERMEDIATE = 'intermediate'
    DIFFICULTY_ADVANCED = 'advanced'
    DIFFICULTY_CHOICES = [
        (DIFFICULTY_BEGINNER, 'Beginner'),
        (DIFFICULTY_INTERMEDIATE, 'Intermediate'),
        (DIFFICULTY_ADVANCED, 'Advanced'),
    ]

    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True, related_name='courses')
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    short_desc = models.CharField(max_length=300, blank=True, null=True)
    description = models.TextField()
    difficulty = models.CharField(max_length=20, choices=DIFFICULTY_CHOICES, default=DIFFICULTY_BEGINNER)
    duration_hours = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True)
    is_published = models.BooleanField(default=True)
    sort_order = models.PositiveIntegerField(default=0)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name='created_courses')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'courses_course'
        ordering = ['sort_order', 'id']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    @property
    def total_lessons(self):
        return self.lessons.count()


class Module(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='modules')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    sort_order = models.PositiveIntegerField(default=1)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'courses_module'
        ordering = ['sort_order', 'id']

    def __str__(self):
        return f"{self.course.title} - {self.title}"

    @property
    def published_lessons(self):
        return self.lessons.filter(is_published=True).order_by('sort_order', 'id')


class Lesson(models.Model):
    TYPE_TEXT = 'text'
    TYPE_VIDEO = 'video'
    TYPE_QUIZ = 'quiz'
    TYPE_INTERACTIVE = 'interactive'
    TYPE_CHOICES = [
        (TYPE_TEXT, 'Text/Reading'),
        (TYPE_VIDEO, 'Video'),
        (TYPE_QUIZ, 'Quiz Assessment'),
        (TYPE_INTERACTIVE, 'Interactive Lab Activity'),
    ]

    module = models.ForeignKey(Module, on_delete=models.CASCADE, related_name='lessons')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='lessons')
    title = models.CharField(max_length=200)
    short_desc = models.CharField(max_length=400, blank=True, null=True, help_text='Brief summary for overview cards')
    difficulty = models.CharField(max_length=20, choices=Course.DIFFICULTY_CHOICES, default=Course.DIFFICULTY_BEGINNER)
    duration_mins = models.PositiveIntegerField(default=20)
    sort_order = models.PositiveIntegerField(default=1)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES, default=TYPE_TEXT)
    is_published = models.BooleanField(default=True)

    # Media & Visual Elements
    featured_image = models.FileField(upload_to='lessons/images/', blank=True, null=True)
    video_url = models.CharField(max_length=500, blank=True, null=True, help_text='YouTube, Vimeo or video URL')

    # Primary Lesson Content (rich formatted HTML)
    content = models.TextField(help_text='HTML or rich formatted educational lesson content.')

    # Structured Organized Lesson Sections (Optional)
    learning_objectives = models.TextField(blank=True, null=True, help_text='Semicolon or newline-separated objectives')
    section_intro = models.TextField(blank=True, null=True, help_text='1. Introduction')
    section_explanation = models.TextField(blank=True, null=True, help_text='3. Technical Deep-Dive Explanation')
    section_examples = models.TextField(blank=True, null=True, help_text='4. Practical Examples & Code Patterns')
    section_demonstration = models.TextField(blank=True, null=True, help_text='5. Practical Demonstration / Walkthrough')
    section_common_mistakes = models.TextField(blank=True, null=True, help_text='6. Common Mistakes & Pitfalls')
    section_best_practices = models.TextField(blank=True, null=True, help_text='7. Security Best Practices')
    section_summary = models.TextField(blank=True, null=True, help_text='8. Summary & Key Takeaways')
    section_further_reading = models.TextField(blank=True, null=True, help_text='9. Further Reading & Standards')

    # Interactive Activities & Assessments
    attached_quiz = models.ForeignKey(
        'quizzes.Quiz', on_delete=models.SET_NULL, null=True, blank=True, related_name='attached_lessons',
        help_text='Optional assessment examination attached to this lesson'
    )
    attached_lab = models.ForeignKey(
        'labs.Lab', on_delete=models.SET_NULL, null=True, blank=True, related_name='attached_lessons',
        help_text='Optional hands-on practical lab attached to this lesson'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'courses_lesson'
        ordering = ['sort_order', 'id']

    def __str__(self):
        return f"{self.course.title} - {self.title}"

    @property
    def objectives_list(self):
        if not self.learning_objectives:
            return []
        # Support both newline and semicolon separation
        text = self.learning_objectives.replace('\r\n', '\n').replace('\r', '\n')
        if '\n' in text:
            items = text.split('\n')
        else:
            items = text.split(';')
        return [item.strip() for item in items if item.strip()]

    @property
    def has_structured_sections(self):
        return any([
            self.section_intro,
            self.section_explanation,
            self.section_examples,
            self.section_demonstration,
            self.section_common_mistakes,
            self.section_best_practices,
            self.section_summary,
            self.section_further_reading
        ])

    @property
    def embed_video_url(self):
        if not self.video_url:
            return ''
        url = self.video_url.strip()
        import re
        # YouTube
        yt_match = re.search(r'(?:youtube\.com\/(?:watch\?v=|embed\/|v\/)|youtu\.be\/)([a-zA-Z0-9_-]{11})', url)
        if yt_match:
            video_id = yt_match.group(1)
            return f"https://www.youtube-nocookie.com/embed/{video_id}?rel=0"
        # Vimeo
        vimeo_match = re.search(r'vimeo\.com\/(?:video\/)?([0-9]+)', url)
        if vimeo_match:
            vimeo_id = vimeo_match.group(1)
            return f"https://player.vimeo.com/video/{vimeo_id}"
        return url


class Resource(models.Model):
    TYPE_CHEATSHEET = 'cheatsheet'
    TYPE_GUIDE = 'guide'
    TYPE_STANDARD = 'standard'
    TYPE_TOOL = 'tool'
    TYPE_CHOICES = [
        (TYPE_CHEATSHEET, 'Cheat Sheet'),
        (TYPE_GUIDE, 'Security Guide'),
        (TYPE_STANDARD, 'Framework / Standard'),
        (TYPE_TOOL, 'Tool Documentation'),
    ]

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True, blank=True)
    description = models.TextField()
    category = models.CharField(max_length=100, default='General Security')
    resource_type = models.CharField(max_length=50, choices=TYPE_CHOICES, default=TYPE_GUIDE)
    url = models.CharField(max_length=255, help_text='Internal or external URL')
    is_external = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'courses_resource'
        ordering = ['title']

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title
