# apps/accounts/permissions.py

from rest_framework.permissions import BasePermission, SAFE_METHODS
from .models import User

class IsSuperAdmin(BasePermission):
    """
    Faqat SuperAdmin roliga ega foydalanuvchilarga ruxsat beradi.
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role == User.Role.SUPER_ADMIN

class IsAdminOrReadOnly(BasePermission):
    """
    Faqat Administrator'larga yozish (CREATE, UPDATE, DELETE) huquqini,
    boshqalarga esa faqat o'qish (GET) huquqini beradi.
    """
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return request.user and request.user.is_authenticated and request.user.role in [User.Role.SUPER_ADMIN, User.Role.ADMINISTRATOR]

class IsSelfOrAdmin(BasePermission):
    """
    Foydalanuvchiga faqat o'z profilini o'zgartirishga yoki
    Admin'larga har qanday profilni o'zgartirishga ruxsat beradi.
    """
    def has_object_permission(self, request, view, obj):
        # Agar Admin bo'lsa, har doim ruxsat bor
        if request.user.is_authenticated and request.user.role in [User.Role.SUPER_ADMIN, User.Role.ADMINISTRATOR]:
            return True
        # Agar o'zining profilini ko'rayotgan bo'lsa
        return obj == request.user

class IsAccountant(BasePermission):
    """
    Faqat Hisobchi (Accountant) roliga ega foydalanuvchilarga ruxsat beradi.
    """
    def has_permission(self, request, view):
        return request.user and request.user.is_authenticated and request.user.role in [User.Role.SUPER_ADMIN, User.Role.ACCOUNTANT]
    

from rest_framework.permissions import BasePermission
# ... (avvalgi importlar)
from apps.groups.models import Group

class IsTeacherOfGroup(BasePermission):
    """
    So'rov yuborayotgan foydalanuvchi ob'ektga bog'langan guruhning o'qituvchisi ekanligini tekshiradi.
    """
    def has_object_permission(self, request, view, obj):
        # SuperAdmin va Admin'larga har doim ruxsat bor
        if request.user.role in [User.Role.SUPER_ADMIN, User.Role.ADMINISTRATOR]:
            return True
        
        # Ob'ektning qaysi modelga tegishliligini tekshiramiz
        group = None
        if hasattr(obj, 'group'): # AttendanceSession, Exam, Lesson
            group = obj.group
        elif isinstance(obj, Group): # Group modelining o'zi
            group = obj
        
        if group:
            return group.teacher == request.user
        
        return False