# apps/tasks/views.py

from rest_framework import viewsets, permissions
from .models import StaffTask
from .serializers import StaffTaskSerializer

class StaffTaskViewSet(viewsets.ModelViewSet):
    queryset = StaffTask.objects.all()
    serializer_class = StaffTaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        # assigned_by maydonini hozirgi user qilib qo'yamiz
        serializer.save(assigned_by=self.request.user)