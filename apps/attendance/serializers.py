from rest_framework import serializers
from .models import AttendanceSession, AttendanceRecord

class AttendanceRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = AttendanceRecord
        fields = ('student', 'status', 'comment')

class AttendanceSessionSerializer(serializers.ModelSerializer):
    records = AttendanceRecordSerializer(many=True)

    class Meta:
        model = AttendanceSession
        fields = ('id', 'group', 'date', 'taken_by', 'records')

    def create(self, validated_data):
        records_data = validated_data.pop('records')
        session = AttendanceSession.objects.create(**validated_data)
        for record_data in records_data:
            AttendanceRecord.objects.create(session=session, **record_data)
        return session