# apps/rooms/models.py

from django.db import models
from django.utils.translation import gettext_lazy as _
from simple_history.models import HistoricalRecords

from apps.core.models import BaseModel

class Room(BaseModel):
    name = models.CharField(_("Room Name"), max_length=100)
    capacity = models.PositiveIntegerField(_("Capacity"))
    location = models.CharField(_("Location"), max_length=255, blank=True, help_text=_("e.g., 2nd floor, main building"))
    is_active = models.BooleanField(_("Is Active"), default=True)

    history = HistoricalRecords()

    def __str__(self):
        return f"{self.name} ({self.capacity} seats)"
    
    class Meta:
        verbose_name = _("Room")
        verbose_name_plural = _("Rooms")
        ordering = ['name']