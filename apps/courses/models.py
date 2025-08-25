# apps/courses/models.py

from django.db import models
from django.utils.translation import gettext_lazy as _
from simple_history.models import HistoricalRecords

from apps.core.models import BaseModel

class Course(BaseModel):
    title = models.CharField(_("Title"), max_length=255, unique=True)
    slug = models.SlugField(_("Slug"), max_length=255, unique=True, help_text=_("A user-friendly URL identifier."))
    description = models.TextField(_("Description"), blank=True, null=True)
    price_monthly = models.DecimalField(_("Monthly Price"), max_digits=10, decimal_places=2)
    duration_months = models.PositiveIntegerField(_("Duration in Months"))
    is_active = models.BooleanField(_("Is Active"), default=True)

    history = HistoricalRecords()

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = _("Course")
        verbose_name_plural = _("Courses")
        ordering = ['title']