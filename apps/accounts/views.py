# apps/accounts/views.py

from rest_framework import viewsets, permissions
from .models import User
from .serializers import UserSerializer
from .permissions import IsSelfOrAdmin

class UserViewSet(viewsets.ModelViewSet):
    """
    Foydalanuvchilarni boshqarish uchun API endpoint.
    Adminlar barcha foydalanuvchilarni ko'ra oladi va tahrirlay oladi.
    Oddiy foydalanuvchilar faqat o'z profillarini ko'ra oladi va tahrirlay oladi.
    """
    queryset = User.objects.all().select_related('student_profile', 'employee_profile')
    serializer_class = UserSerializer

    def get_permissions(self):
        """
        Action'ga qarab tegishli ruxsatlarni belgilaydi.
        """
        if self.action == 'create':
            # Har qanday foydalanuvchi ro'yxatdan o'ta oladi
            permission_classes = [permissions.AllowAny]
        elif self.action in ['update', 'partial_update', 'destroy', 'retrieve']:
            # O'z profilini yoki Admin boshqa profilni o'zgartirishi
            permission_classes = [IsSelfOrAdmin]
        else: # list action
            # Ro'yxatni faqat Admin ko'ra oladi
            permission_classes = [permissions.IsAdminUser] 
        return [permission() for permission in permission_classes]
    
    
    



    def get_queryset(self):
        """
        Admin bo'lmasa, faqat o'z ma'lumotini qaytaradi.
        """
        user = self.request.user
        if user.is_staff or user.role in [User.Role.SUPER_ADMIN, User.Role.ADMINISTRATOR]:
            return User.objects.all().select_related('student_profile', 'employee_profile')
        return User.objects.filter(pk=user.pk).select_related('student_profile', 'employee_profile')