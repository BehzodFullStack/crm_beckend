# apps/payments/admin.py

from django.contrib import admin
from .models import Invoice, Payment

class PaymentInline(admin.TabularInline):
    model = Payment
    extra = 0
    readonly_fields = ('paid_at',)

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ('student', 'group', 'amount', 'due_date', 'status', 'issued_at')
    list_filter = ('status', 'due_date', 'group__course')
    search_fields = ('student__first_name', 'student__last_name', 'group__name')
    autocomplete_fields = ('student', 'group')
    inlines = [PaymentInline]

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ('invoice', 'paid_amount', 'paid_at', 'method')
    list_filter = ('method', 'paid_at')
    search_fields = ('invoice__student__first_name', 'invoice__student__last_name')
    autocomplete_fields = ('invoice',)