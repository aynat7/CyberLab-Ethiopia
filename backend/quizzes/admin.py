from django.contrib import admin
from .models import Quiz, Question, AnswerOption, QuizAttempt


class AnswerOptionInline(admin.TabularInline):
    model = AnswerOption
    extra = 3
    fields = ('option_text', 'is_correct', 'sort_order')
    ordering = ('sort_order',)


class QuestionInline(admin.StackedInline):
    model = Question
    extra = 0
    fields = ('question', 'explanation', 'points', 'sort_order')
    ordering = ('sort_order',)
    show_change_link = True


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'course', 'passing_score', 'time_limit_mins', 'max_attempts', 'total_questions_count', 'created_at')
    list_filter = ('course', 'passing_score')
    search_fields = ('title', 'description', 'course__title')
    inlines = [QuestionInline]
    fieldsets = (
        (None, {
            'fields': ('course', 'title', 'description')
        }),
        ('Settings', {
            'fields': ('passing_score', 'time_limit_mins', 'max_attempts')
        }),
    )

    def total_questions_count(self, obj):
        return obj.questions.count()
    total_questions_count.short_description = 'Questions'


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ('question_preview', 'quiz', 'points', 'sort_order')
    list_filter = ('quiz__course', 'quiz')
    search_fields = ('question', 'explanation', 'quiz__title')
    list_editable = ('sort_order', 'points')
    inlines = [AnswerOptionInline]
    ordering = ('quiz', 'sort_order')

    def question_preview(self, obj):
        if len(obj.question) > 80:
            return f"{obj.question[:80]}..."
        return obj.question
    question_preview.short_description = 'Question'


@admin.register(AnswerOption)
class AnswerOptionAdmin(admin.ModelAdmin):
    list_display = ('option_text', 'question', 'is_correct', 'sort_order')
    list_filter = ('is_correct', 'question__quiz')
    search_fields = ('option_text', 'question__question')
    list_editable = ('is_correct', 'sort_order')


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ('user', 'quiz', 'score', 'max_score', 'passed', 'started_at', 'completed_at')
    list_filter = ('passed', 'quiz', 'started_at')
    search_fields = ('user__username', 'user__email', 'quiz__title')
    readonly_fields = ('started_at', 'completed_at')
