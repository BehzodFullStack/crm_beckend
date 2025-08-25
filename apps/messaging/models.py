# apps/messaging/models.py

from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _

from apps.core.models import BaseModel

class SmsTemplate(BaseModel):
    code = models.CharField(_("Template Code"), max_length=50, unique=True, help_text=_("e.g., 'UNEXCUSED_ABSENCE'"))
    text = models.TextField(_("Text"), help_text=_("Use placeholders like {student_name}, {group_name}, {date}"))

    def __str__(self):
        return self.code

class SmsLog(BaseModel):
    class Status(models.TextChoices):
        PENDING = "PENDING", _("Pending")
        SENT = "SENT", _("Sent")
        FAILED = "FAILED", _("Failed")
    
    recipient_phone = models.CharField(_("Recipient Phone"), max_length=20)
    message = models.TextField(_("Message"))
    status = models.CharField(_("Status"), max_length=10, choices=Status.choices, default=Status.PENDING)
    provider_id = models.CharField(_("Provider ID"), max_length=255, null=True, blank=True)
    sent_at = models.DateTimeField(_("Sent At"), null=True, blank=True)

    def __str__(self):
        return f"SMS to {self.recipient_phone} - {self.status}"