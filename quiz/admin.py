from django.contrib import admin
from .models import Quiz, Question, Choice, Attempt, AttemptAnswer


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 1
    fields = ['choice_text', 'is_correct', 'order']
    ordering = ['order']


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1
    fields = ['question_text', 'marks', 'order']
    ordering = ['order']


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ['title', 'duration_minutes', 'total_marks', 'passing_marks', 'question_count', 'is_active', 'created_at']
    list_filter = ['is_active', 'created_at']
    search_fields = ['title', 'description']
    readonly_fields = ['created_at', 'updated_at']
    fieldsets = (
        ('Quiz Information', {
            'fields': ('title', 'description')
        }),
        ('Settings', {
            'fields': ('duration_minutes', 'total_marks', 'passing_marks', 'is_active')
        }),
        ('Metadata', {
            'fields': ('created_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    inlines = [QuestionInline]

    def question_count(self, obj):
        return obj.questions.count()
    question_count.short_description = 'Questions'

    def save_model(self, request, obj, form, change):
        if not change:
            obj.created_by = request.user
        super().save_model(request, obj, form, change)


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ['question_preview', 'quiz', 'marks', 'order', 'choice_count']
    list_filter = ['quiz', 'marks']
    search_fields = ['question_text', 'quiz__title']
    fieldsets = (
        ('Question Details', {
            'fields': ('quiz', 'question_text', 'marks', 'order')
        }),
    )
    inlines = [ChoiceInline]

    def question_preview(self, obj):
        return obj.question_text[:50] + '...' if len(obj.question_text) > 50 else obj.question_text
    question_preview.short_description = 'Question'

    def choice_count(self, obj):
        return obj.choices.count()
    choice_count.short_description = 'Choices'


@admin.register(Choice)
class ChoiceAdmin(admin.ModelAdmin):
    list_display = ['choice_preview', 'question', 'is_correct', 'order']
    list_filter = ['is_correct', 'question__quiz']
    search_fields = ['choice_text', 'question__question_text']
    readonly_fields = ['question']

    def choice_preview(self, obj):
        return obj.choice_text[:50] + '...' if len(obj.choice_text) > 50 else obj.choice_text
    choice_preview.short_description = 'Choice'


@admin.register(Attempt)
class AttemptAdmin(admin.ModelAdmin):
    list_display = ['user', 'quiz', 'total_marks_obtained', 'total_marks', 'percentage', 'is_passed', 'completed_at']
    list_filter = ['is_passed', 'completed_at', 'quiz']
    search_fields = ['user__username', 'quiz__title']
    readonly_fields = ['user', 'quiz', 'started_at', 'completed_at', 'total_marks', 'total_marks_obtained']

    def percentage(self, obj):
        if obj.total_marks > 0:
            pct = (obj.total_marks_obtained / obj.total_marks) * 100
            return f"{pct:.1f}%"
        return "0%"
    percentage.short_description = 'Score %'

    def has_add_permission(self, request):
        return False


@admin.register(AttemptAnswer)
class AttemptAnswerAdmin(admin.ModelAdmin):
    list_display = ['attempt', 'question_preview', 'selected_choice_preview', 'is_correct', 'marks_obtained']
    list_filter = ['is_correct', 'attempt__quiz', 'answered_at']
    search_fields = ['attempt__user__username', 'question__question_text']
    readonly_fields = ['attempt', 'question', 'selected_choice', 'is_correct', 'marks_obtained']

    def question_preview(self, obj):
        text = obj.question.question_text
        return text[:50] + '...' if len(text) > 50 else text
    question_preview.short_description = 'Question'

    def selected_choice_preview(self, obj):
        if obj.selected_choice:
            text = obj.selected_choice.choice_text
            return text[:40] + '...' if len(text) > 40 else text
        return 'Not Answered'
    selected_choice_preview.short_description = 'Selected Choice'

    def has_add_permission(self, request):
        return False

