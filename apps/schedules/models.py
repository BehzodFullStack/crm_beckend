# apps/schedules/models.py

from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.exceptions import ValidationError

from apps.core.models import BaseModel

class Lesson(BaseModel):
    class Weekday(models.IntegerChoices):
        MONDAY = 1, _("Monday")
        TUESDAY = 2, _("Tuesday")
        WEDNESDAY = 3, _("Wednesday")
        THURSDAY = 4, _("Thursday")
        FRIDAY = 5, _("Friday")
        SATURDAY = 6, _("Saturday")
        SUNDAY = 7, _("Sunday")

    group = models.ForeignKey('groups.Group', on_delete=models.CASCADE, related_name='lessons')
    room = models.ForeignKey('rooms.Room', on_delete=models.PROTECT, related_name='lessons')
    weekday = models.IntegerField(_("Day of the Week"), choices=Weekday.choices)
    start_time = models.TimeField(_("Start Time"))
    end_time = models.TimeField(_("End Time"))
    is_active = models.BooleanField(_("Is Active"), default=True)

    def clean(self):
        # Vaqtlar to'g'riligini tekshirish
        if self.start_time >= self.end_time:
            raise ValidationError(_("Start time must be before end time."))
        
        # Xona bandligini tekshirish
        overlapping_lessons = Lesson.objects.filter(
            room=self.room,
            weekday=self.weekday,
            start_time__lt=self.end_time,
            end_time__gt=self.start_time
        ).exclude(pk=self.pk)

        if overlapping_lessons.exists():
            raise ValidationError(
                _("This room is already booked at this time on this day.")
            )

    def __str__(self):
        return f"{self.group.name} - {self.get_weekday_display()} ({self.start_time}-{self.end_time}) in {self.room.name}"

    class Meta:
        verbose_name = _("Lesson")
        verbose_name_plural = _("Lessons")
        unique_together = ('group', 'weekday', 'start_time') # Bir guruhning bir kunda bir vaqtda faqat bitta darsi bo'lishi mumkin