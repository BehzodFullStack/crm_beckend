# apps/tasks/serializers.py

from rest_framework import serializers
from .models import StaffTask

class StaffTaskSerializer(serializers.ModelSerializer):
    # assigned_by ni o'qish faqat o'qishga, yaratishda avtomatik o'zlashtirish uchun
    assigned_by = serializers.ReadOnlyField(source='assigned_by.username')  # yoki 'email' yoki 'id'

    class Meta:
        model = StaffTask
        fields = '__all__'