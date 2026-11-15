from django.contrib import admin
from .models import Category, Course, Module, Lesson


class LessonInline(admin.TabularInline):
    model = Lesson
    extra = 0
    fields = ('title', 'module', 'type', 'duration_mins', 'sort_order')
    ordering = ('sort_order',)


class ModuleInline(admin.TabularInline):
    model = Module
    extra = 0
    fields = ('title', 'sort_order')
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
    list_display = ('title', 'course', 'module', 'type', 'duration_mins', 'sort_order')
    list_filter = ('type', 'course')
    search_fields = ('title', 'content')
    list_editable = ('sort_order',)
