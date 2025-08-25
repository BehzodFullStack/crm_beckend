from rest_framework import viewsets
from .models import Invoice, Payment
from .serializers import InvoiceSerializer, PaymentSerializer
# Ruxsatlar keyinroq aniqlashtiriladi (masalan, IsAccountant)
from apps.accounts.permissions import IsAdminOrReadOnly 

class InvoiceViewSet(viewsets.ModelViewSet):
    queryset = Invoice.objects.select_related('student').prefetch_related('payments').all()
    serializer_class = InvoiceSerializer
    permission_classes = [IsAdminOrReadOnly]
    filterset_fields = ['student', 'group', 'status']

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.select_related('invoice__student').all()
    serializer_class = PaymentSerializer
    permission_classes = [IsAdminOrReadOnly]
    filterset_fields = ['invoice', 'method']