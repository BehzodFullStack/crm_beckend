# apps/groups/views.py

from rest_framework import viewsets, status # status qo'shildi
from rest_framework.decorators import action # action qo'shildi
from rest_framework.response import Response # Response qo'shildi
from django.shortcuts import get_object_or_404
from apps.accounts.models import User

from .models import Group, GroupStudent
from .serializers import GroupSerializer, GroupStudentSerializer
from apps.accounts.permissions import IsAdminOrReadOnly

class GroupViewSet(viewsets.ModelViewSet):
    # ... (avvalgi kod o'zgarishsiz)

    @action(detail=True, methods=['post'], url_path='add-student')
    def add_student(self, request, pk=None):
        """Guruhga o'quvchi qo'shish."""
        group = self.get_object()
        student_id = request.data.get('student_id')

        if not student_id:
            return Response({'error': 'student_id is required'}, status=status.HTTP_400_BAD_REQUEST)

        student = get_object_or_404(User, id=student_id, role=User.Role.STUDENT)

        group_student, created = GroupStudent.objects.get_or_create(group=group, student=student)
        
        if not created and group_student.is_active:
            return Response({'message': 'Student already in this group'}, status=status.HTTP_400_BAD_REQUEST)
        
        group_student.is_active = True
        group_student.save()
        serializer = GroupStudentSerializer(group_student)
        return Response(serializer.data, status=status.HTTP_201_CREATED)

    @action(detail=True, methods=['post'], url_path='remove-student')
    def remove_student(self, request, pk=None):
        """Guruhdan o'quvchini olib tashlash (arxivlash)."""
        group = self.get_object()
        student_id = request.data.get('student_id')

        if not student_id:
            return Response({'error': 'student_id is required'}, status=status.HTTP_400_BAD_REQUEST)
        
        group_student = get_object_or_404(GroupStudent, group=group, student__id=student_id)
        
        group_student.is_active = False
        group_student.left_at = timezone.now().date()
        group_student.save()

        return Response({'message': 'Student removed from group successfully'}, status=status.HTTP_200_OK)