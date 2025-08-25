from rest_framework import viewsets
from .models import Lesson
from .serializers import LessonSerializer
from apps.accounts.permissions import IsAdminOrReadOnly

class LessonViewSet(viewsets.ModelViewSet):
    queryset = Lesson.objects.select_related('group', 'room').all()
    serializer_class = LessonSerializer
    permission_classes = [IsAdminOrReadOnly]
    filterset_fields = ['group', 'room', 'weekday'] # ?group=<id> kabi filtrlash uchun