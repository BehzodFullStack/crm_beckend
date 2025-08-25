# apps/groups/admin.py

from django.contrib import admin
from .models import Group, GroupStudent

class GroupStudentInline(admin.TabularInline):
    model = GroupStudent
    extra = 1
    autocomplete_fields = ('student',)

@admin.register(Group)
class GroupAdmin(admin.ModelAdmin):
    list_display = ('name', 'course', 'teacher', 'status', 'planned_start', 'room')
    list_filter = ('status', 'course', 'teacher', 'room')
    search_fields = ('name', 'course__title', 'teacher__first_name', 'teacher__last_name')
    autocomplete_fields = ('course', 'teacher', 'room')
    inlines = [GroupStudentInline]