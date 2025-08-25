# apps/groups/models.py

from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _
from simple_history.models import HistoricalRecords

from apps.core.models import BaseModel

class Group(BaseModel):
    class GroupStatus(models.TextChoices):
        PLANNING = "PLANNING", _("Planning")
        ACTIVE = "ACTIVE", _("Active")
        COMPLETED = "COMPLETED", _("Completed")
        ARCHIVED = "ARCHIVED", _("Archived")

    name = models.CharField(_("Group Name"), max_length=255)
    course = models.ForeignKey('courses.Course', on_delete=models.PROTECT, related_name='groups')
    teacher = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name='teaching_groups',
        limit_choices_to={'role': 'TEACHER'}
    )
    status = models.CharField(_("Status"), max_length=20, choices=GroupStatus.choices, default=GroupStatus.PLANNING)
    
    planned_start = models.DateField(_("Planned Start Date"))
    planned_end = models.DateField(_("Planned End Date"))
    actual_start = models.DateField(_("Actual Start Date"), null=True, blank=True)
    actual_end = models.DateField(_("Actual End Date"), null=True, blank=True)
    
    room = models.ForeignKey('rooms.Room', on_delete=models.SET_NULL, null=True, blank=True, related_name='groups')
    students = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        through='GroupStudent',
        related_name='enrolled_groups',
        limit_choices_to={'role': 'STUDENT'}
    )

    history = HistoricalRecords()

    def __str__(self):
        return f"{self.name} ({self.course.title})"

    class Meta:
        verbose_name = _("Group")
        verbose_name_plural = _("Groups")
        ordering = ['-planned_start', 'name']


class GroupStudent(BaseModel):
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        limit_choices_to={'role': 'STUDENT'}
    )
    joined_at = models.DateField(auto_now_add=True)
    left_at = models.DateField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        verbose_name = _("Group Student")
        verbose_name_plural = _("Group Students")
        unique_together = ('group', 'student') # Bir o'quvchi bir guruhga faqat bir marta qo'shilishi mumkin