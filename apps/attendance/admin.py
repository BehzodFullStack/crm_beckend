# apps/attendance/admin.py

from django.contrib import admin
from .models import AttendanceSession, AttendanceRecord

class AttendanceRecordInline(admin.TabularInline):
    model = AttendanceRecord
    extra = 0
    autocomplete_fields = ('student',)

@admin.register(AttendanceSession)
class AttendanceSessionAdmin(admin.ModelAdmin):
    list_display = ('group', 'date', 'taken_by')
    list_filter = ('date', 'group__course')
    search_fields = ('group__name',)
    autocomplete_fields = ('group', 'taken_by')
    inlines = [AttendanceRecordInline]