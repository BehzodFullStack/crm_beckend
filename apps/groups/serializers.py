from rest_framework import serializers
from .models import Group, GroupStudent
from apps.accounts.serializers import UserSerializer # O'quvchi va o'qituvchi ma'lumotlarini ko'rsatish uchun

class GroupStudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = GroupStudent
        fields = ('student', 'joined_at', 'is_active')

class GroupSerializer(serializers.ModelSerializer):
    # Nested ma'lumotlarni faqat o'qish uchun (read_only) ko'rsatamiz
    course_title = serializers.CharField(source='course.title', read_only=True)
    teacher_name = serializers.CharField(source='teacher.get_full_name', read_only=True)
    
    class Meta:
        model = Group
        fields = '__all__'