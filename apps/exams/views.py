# apps/exams/views.py

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Exam, ExamResult
from .serializers import ExamSerializer, ExamResultSerializer
from apps.accounts.permissions import IsTeacherOfGroup, IsAdminOrReadOnly

class ExamViewSet(viewsets.ModelViewSet):
    """
    Imtihonlar va ularning natijalarini boshqarish uchun API endpoint.
    """
    queryset = Exam.objects.select_related('group', 'created_by').prefetch_related('results__student').all()
    serializer_class = ExamSerializer

    def get_permissions(self):
        """
        Action'ga qarab ruxsatlarni belgilaydi.
        O'qituvchi faqat o'z guruhiga imtihon qo'sha oladi/o'zgartira oladi.
        Admin hamma narsani qila oladi.
        Boshqalar (masalan, o'quvchi) faqat ko'ra oladi (keyinchalik permission'lar aniqlashtiriladi).
        """
        # `IsTeacherOfGroup` ob'ekt darajasida ishlaydi (has_object_permission).
        # Shuning uchun uni update/destroy kabi action'larda ishlatamiz.
        if self.action in ['update', 'partial_update', 'destroy']:
            permission_classes = [IsAuthenticated, IsTeacherOfGroup]
        # Yaratish (create) vaqida guruh ma'lumoti so'rovning tanasida kelgani uchun,
        # biz bu tekshiruvni serializer yoki perform_create ichida qilishimiz mumkin.
        # Hozircha umumiy qoidani qo'llaymiz.
        elif self.action == 'create':
             permission_classes = [IsAuthenticated] # O'qituvchi ekanligini keyin tekshiramiz
        else: # list, retrieve
            permission_classes = [IsAuthenticated] # Hozircha tizimga kirgan hamma ko'ra olsin
        
        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        """
        Imtihon yaratayotganda, yaratuvchi sifatida joriy foydalanuvchini belgilaydi.
        Va uning shu guruhning o'qituvchisi ekanligini tekshiradi.
        """
        group = serializer.validated_data.get('group')
        user = self.request.user

        # SuperAdmin/Admin tekshiruvdan o'tadi
        if user.role not in ['SUPER_ADMIN', 'ADMINISTRATOR'] and group.teacher != user:
            raise serializers.ValidationError("You can only create exams for your own groups.")
            
        serializer.save(created_by=user)

class ExamResultViewSet(viewsets.ModelViewSet):
    """
    Imtihon natijalarini boshqarish uchun API endpoint.
    Hozircha bu endpoint'ni faqat Admin'lar uchun ochiq qoldiramiz.
    Keyinchalik o'qituvchilar uchun ruxsatlar qo'shiladi.
    """
    queryset = ExamResult.objects.select_related('exam', 'student').all()
    serializer_class = ExamResultSerializer
    permission_classes = [IsAdminOrReadOnly]
    filterset_fields = ['exam', 'student']