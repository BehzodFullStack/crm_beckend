# apps/payments/models.py

from django.db import models
from django.conf import settings
from django.utils import timezone
from django.utils.translation import gettext_lazy as _

from apps.core.models import BaseModel

class Invoice(BaseModel):
    class Status(models.TextChoices):
        UNPAID = "UNPAID", _("Unpaid")
        PARTIALLY_PAID = "PARTIALLY_PAID", _("Partially Paid")
        PAID = "PAID", _("Paid")
        CANCELED = "CANCELED", _("Canceled")

    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='invoices', limit_choices_to={'role': 'STUDENT'})
    group = models.ForeignKey('groups.Group', on_delete=models.SET_NULL, null=True, blank=True, related_name='invoices')
    amount = models.DecimalField(_("Amount"), max_digits=12, decimal_places=2)
    due_date = models.DateField(_("Due Date"))
    status = models.CharField(_("Status"), max_length=20, choices=Status.choices, default=Status.UNPAID)
    issued_at = models.DateTimeField(_("Issued At"), default=timezone.now)

    def __str__(self):
        return f"Invoice for {self.student.get_full_name()} - Amount: {self.amount}"

class Payment(BaseModel):
    class Method(models.TextChoices):
        CASH = "CASH", _("Cash")
        CARD = "CARD", _("Card")
        BANK_TRANSFER = "BANK_TRANSFER", _("Bank Transfer")
        OTHER = "OTHER", _("Other")

    invoice = models.ForeignKey(Invoice, on_delete=models.PROTECT, related_name='payments')
    paid_amount = models.DecimalField(_("Paid Amount"), max_digits=12, decimal_places=2)
    paid_at = models.DateTimeField(_("Paid At"), default=timezone.now)
    method = models.CharField(_("Payment Method"), max_length=20, choices=Method.choices, default=Method.CASH)
    note = models.TextField(_("Note"), blank=True, null=True)

    def __str__(self):
        return f"Payment of {self.paid_amount} for {self.invoice}"
    