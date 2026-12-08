from django.contrib import admin
from .models import Category, Course, Module, Lesson, Resource


class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 0
    fields = ('title', 'module', 'type', 'difficulty', 'duration_mins', 'is_published', 'sort_order')
    ordering = ('sort_order',)


class ModuleInline(admin.TabularInline):
    model = Module
    extra = 0
    fields = ('title', 'is_published', 'sort_order')
    ordering = ('sort_order',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'icon', 'created_at')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'difficulty', 'duration_hours', 'is_published', 'sort_order', 'created_at')
    list_filter = ('difficulty', 'is_published', 'category')
    search_fields = ('title', 'description')
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ('is_published', 'sort_order')
    inlines = [ModuleInline, LessonInline]
    fieldsets = (
        (None, {
            'fields': ('title', 'slug', 'category', 'short_desc', 'description')
        }),
        ('Settings', {
            'fields': ('difficulty', 'duration_hours', 'is_published', 'sort_order', 'created_by')
        }),
    )


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'sort_order', 'created_at')
    list_filter = ('course',)
    search_fields = ('title',)
    list_editable = ('sort_order',)


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'module', 'type', 'difficulty', 'duration_mins', 'is_published', 'sort_order')
    list_filter = ('type', 'difficulty', 'is_published', 'course')
    search_fields = ('title', 'content', 'short_desc')
    list_editable = ('is_published', 'sort_order')
    fieldsets = (
        ('Overview', {
            'fields': ('title', 'course', 'module', 'short_desc', 'type', 'difficulty', 'duration_mins', 'sort_order', 'is_published')
        }),
        ('Media & External Resources', {
            'fields': ('featured_image', 'video_url')
        }),
        ('Primary Content', {
            'fields': ('content', 'learning_objectives')
        }),
        ('Structured Content Sections (Optional)', {
            'classes': ('collapse',),
            'fields': (
                'section_intro',
                'section_explanation',
                'section_examples',
                'section_demonstration',
                'section_common_mistakes',
                'section_best_practices',
                'section_summary',
                'section_further_reading',
            )
        }),
        ('Attached Assessments & Labs', {
            'fields': ('attached_quiz', 'attached_lab')
        }),
    )


@admin.register(Resource)
class ResourceAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'resource_type', 'is_external', 'is_published', 'created_at')
    list_filter = ('resource_type', 'is_external', 'is_published', 'category')
    search_fields = ('title', 'description', 'url')
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ('is_published',)

