# apps/exams/admin.py

from django.contrib import admin
from .models import Exam, ExamResult

class ExamResultInline(admin.TabularInline):
    model = ExamResult
    extra = 0
    autocomplete_fields = ('student',)

@admin.register(Exam)
class ExamAdmin(admin.ModelAdmin):
    list_display = ('group', 'type', 'date', 'max_score', 'created_by')
    list_filter = ('type', 'date', 'group__course')
    search_fields = ('group__name',)
    autocomplete_fields = ('group', 'created_by')
    inlines = [ExamResultInline]