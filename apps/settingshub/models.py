# apps/settingshub/models.py

from django.db import models
from django.utils.translation import gettext_lazy as _

from apps.core.models import BaseModel

class SystemSetting(BaseModel):
    key = models.CharField(_("Key"), max_length=100, unique=True, help_text=_("e.g., 'MAX_FILE_UPLOAD_SIZE_MB'"))
    value = models.CharField(_("Value"), max_length=255)
    
    def __str__(self):
        return self.key