from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import AttendanceSession
from .serializers import AttendanceSessionSerializer
from apps.accounts.permissions import IsTeacherOfGroup, IsAdminOrReadOnly

class AttendanceSessionViewSet(viewsets.ModelViewSet):
    queryset = AttendanceSession.objects.prefetch_related('records').all()
    serializer_class = AttendanceSessionSerializer
    
    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsTeacherOfGroup()]
        return [IsAdminOrReadOnly()] # Faqat Admin ro'yxatni ko'ra oladi