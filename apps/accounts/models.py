from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _
from simple_history.models import HistoricalRecords

from apps.core.models import BaseModel


class User(AbstractUser):
    class Role(models.TextChoices):
        SUPER_ADMIN = "SUPER_ADMIN", _("SuperAdmin")
        ADMINISTRATOR = "ADMINISTRATOR", _("Administrator")
        TEACHER = "TEACHER", _("Teacher")
        ACCOUNTANT = "ACCOUNTANT", _("Accountant")
        STUDENT = "STUDENT", _("Student")

    role = models.CharField(_("Role"), max_length=50, choices=Role.choices, default=Role.ADMINISTRATOR)
    phone = models.CharField(_("Phone Number"), max_length=20, unique=True, null=True, blank=True)
    # email field is not required for login, username will be used
    email = models.EmailField(_('email address'), blank=True, null=True)

    history = HistoricalRecords()

    def __str__(self):
        return self.get_full_name() or self.username


class EmployeeProfile(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='employee_profile')
    position = models.CharField(max_length=100)
    passport_info = models.CharField(max_length=20, blank=True, null=True)
    # ... any other employee-specific fields

    def __str__(self):
        return f"Employee: {self.user}"


class StudentProfile(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    parent_name = models.CharField(max_length=255, blank=True, null=True)
    parent_phone = models.CharField(max_length=20, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    birth_date = models.DateField(blank=True, null=True)
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True)

    def __str__(self):
        return f"Student: {self.user}"