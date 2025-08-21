# apps/accounts/serializers.py

from rest_framework import serializers
from .models import User, StudentProfile, EmployeeProfile

class StudentProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudentProfile
        fields = ('parent_name', 'parent_phone', 'address', 'birth_date', 'avatar')


class EmployeeProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeProfile
        fields = ('position', 'passport_info')


class UserSerializer(serializers.ModelSerializer):
    student_profile = StudentProfileSerializer(required=False)
    employee_profile = EmployeeProfileSerializer(required=False)

    class Meta:
        model = User
        fields = (
            'id', 'username', 'first_name', 'last_name', 'phone', 'role', 
            'password', 'student_profile', 'employee_profile'
        )
        extra_kwargs = {
            'password': {'write_only': True},
        }

    def create(self, validated_data):
        # Profillarni asosiy ma'lumotlardan ajratib olamiz
        student_profile_data = validated_data.pop('student_profile', None)
        employee_profile_data = validated_data.pop('employee_profile', None)
        
        # Parolni hash'lab, yangi user yaratamiz
        user = User.objects.create_user(**validated_data)

        # Agar profil ma'lumotlari kelgan bo'lsa, tegishli profilni yaratamiz
        if user.role == User.Role.STUDENT and student_profile_data:
            StudentProfile.objects.create(user=user, **student_profile_data)
        elif user.role in [User.Role.TEACHER, User.Role.ACCOUNTANT, User.Role.ADMINISTRATOR] and employee_profile_data:
            EmployeeProfile.objects.create(user=user, **employee_profile_data)
            
        return user

    def update(self, instance, validated_data):
        # Profillarni alohida update qilamiz
        student_profile_data = validated_data.pop('student_profile', None)
        employee_profile_data = validated_data.pop('employee_profile', None)

        # Foydalanuvchi ma'lumotlarini yangilaymiz
        instance = super().update(instance, validated_data)

        # Agar parol o'zgartirilayotgan bo'lsa, uni set_password orqali o'rnatamiz
        if 'password' in validated_data:
            instance.set_password(validated_data['password'])
            instance.save()
        
        # Profillarni yangilaymiz
        if student_profile_data:
            StudentProfile.objects.update_or_create(user=instance, defaults=student_profile_data)
        if employee_profile_data:
            EmployeeProfile.objects.update_or_create(user=instance, defaults=employee_profile_data)
            
        return instance