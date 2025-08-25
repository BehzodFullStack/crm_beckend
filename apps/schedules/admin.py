# apps/schedules/admin.py

from django.contrib import admin
from .models import Lesson

@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):
    list_display = ('group', 'room', 'weekday', 'start_time', 'end_time', 'is_active')
    list_filter = ('weekday', 'room', 'group__course')
    search_fields = ('group__name',)
    autocomplete_fields = ('group', 'room')