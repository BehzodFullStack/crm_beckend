from rest_framework import serializers
from .models import Exam, ExamResult

class ExamResultSerializer(serializers.ModelSerializer):
    class Meta:
        model = ExamResult
        fields = ('student', 'score', 'comment')

class ExamSerializer(serializers.ModelSerializer):
    results = ExamResultSerializer(many=True, write_only=True, required=False)

    class Meta:
        model = Exam
        fields = ('id', 'group', 'type', 'date', 'max_score', 'created_by', 'results')

    def create(self, validated_data):
        results_data = validated_data.pop('results', [])
        exam = Exam.objects.create(**validated_data)
        for result_data in results_data:
            ExamResult.objects.create(exam=exam, **result_data)
        return exam

from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Exam
from .serializers import ExamSerializer
from apps.accounts.permissions import IsTeacherOfGroup, IsAdminOrReadOnly

class ExamViewSet(viewsets.ModelViewSet):
    queryset = Exam.objects.select_related('group').prefetch_related('results').all()
    serializer_class = ExamSerializer

    def get_permissions(self):
        if self.action in ['create', 'update', 'partial_update', 'destroy']:
            return [IsAuthenticated(), IsTeacherOfGroup()]
        return [IsAdminOrReadOnly()]