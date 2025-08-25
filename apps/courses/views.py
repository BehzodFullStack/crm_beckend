from rest_framework import viewsets
from .models import Course
from .serializers import CourseSerializer
from apps.accounts.permissions import IsAdminOrReadOnly

class CourseViewSet(viewsets.ModelViewSet):
    queryset = Course.objects.filter(is_active=True)
    serializer_class = CourseSerializer
    permission_classes = [IsAdminOrReadOnly]