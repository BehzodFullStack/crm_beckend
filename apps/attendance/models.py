# apps/attendance/models.py

from django.db import models
from django.conf import settings
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from apps.core.models import BaseModel

class AttendanceSession(BaseModel):
    """Bir dars uchun ochilgan davomat sessiyasi."""
    group = models.ForeignKey('groups.Group', on_delete=models.CASCADE, related_name='attendance_sessions')
    lesson = models.ForeignKey('schedules.Lesson', on_delete=models.SET_NULL, null=True, blank=True, help_text=_("If linked to a scheduled lesson"))
    date = models.DateField(_("Date"), default=timezone.now)
    taken_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='taken_attendances')
    
    class Meta:
        verbose_name = _("Attendance Session")
        verbose_name_plural = _("Attendance Sessions")
        unique_together = ('group', 'date') # Bir guruh uchun bir kunda faqat bitta davomat sessiyasi bo'ladi

    def __str__(self):
        return f"Attendance for {self.group.name} on {self.date}"

class AttendanceRecord(BaseModel):
    """Har bir o'quvchining ma'lum bir sessiyadagi holati."""
    class Status(models.TextChoices):
        PRESENT = "PRESENT", _("Present")
        ABSENT = "ABSENT", _("Absent")
        EXCUSED_ABSENCE = "EXCUSED_ABSENCE", _("Excused Absence") # Sababli qatnashmagan
    
    session = models.ForeignKey(AttendanceSession, on_delete=models.CASCADE, related_name='records')
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='attendance_records', limit_choices_to={'role': 'STUDENT'})
    status = models.CharField(_("Status"), max_length=20, choices=Status.choices)
    comment = models.CharField(_("Comment"), max_length=255, blank=True, null=True)

    class Meta:
        verbose_name = _("Attendance Record")
        verbose_name_plural = _("Attendance Records")
        unique_together = ('session', 'student')

    def __str__(self):
        return f"{self.student.get_full_name()} - {self.get_status_display()}"