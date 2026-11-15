from django.contrib import admin
from .models import Lab, LabTask, LabProgress


class LabTaskInline(admin.TabularInline):
    model = LabTask
    extra = 1
    fields = ('task_number', 'title', 'expected_answer', 'points', 'hint')


@admin.register(Lab)
class LabAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'difficulty', 'lab_type', 'estimated_time', 'points', 'is_published', 'sort_order')
    list_filter = ('category', 'difficulty', 'lab_type', 'is_published')
    search_fields = ('title', 'description', 'scenario')
    prepopulated_fields = {'slug': ('title',)}
    list_editable = ('is_published', 'sort_order')
    inlines = [LabTaskInline]
    fieldsets = (
        ('Overview', {
            'fields': ('title', 'slug', 'category', 'course', 'difficulty', 'lab_type', 'estimated_time', 'points', 'sort_order', 'is_published')
        }),
        ('Description & Scenario', {
            'fields': ('description', 'scenario', 'objectives', 'required_knowledge')
        }),
        ('Instructions & Evaluation', {
            'fields': ('instructions', 'hints', 'completion_criteria')
        }),
    )


@admin.register(LabTask)
class LabTaskAdmin(admin.ModelAdmin):
    list_display = ('lab', 'task_number', 'title', 'points', 'expected_answer')
    list_filter = ('lab',)
    search_fields = ('title', 'description', 'expected_answer')


@admin.register(LabProgress)
class LabProgressAdmin(admin.ModelAdmin):
    list_display = ('user', 'lab', 'completed', 'score', 'attempts', 'completed_at', 'last_attempt')
    list_filter = ('completed', 'lab')
    search_fields = ('user__username', 'lab__title')
    readonly_fields = ('last_attempt', 'completed_at')
