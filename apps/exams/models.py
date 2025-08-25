# apps/exams/models.py

from django.db import models
from django.conf import settings
from django.utils.translation import gettext_lazy as _

from apps.core.models import BaseModel

class Exam(BaseModel):
    class ExamType(models.TextChoices):
        MIDTERM = "MIDTERM", _("Midterm")
        FINAL = "FINAL", _("Final")
        QUIZ = "QUIZ", _("Quiz")
        OTHER = "OTHER", _("Other")
    
    group = models.ForeignKey('groups.Group', on_delete=models.CASCADE, related_name='exams')
    type = models.CharField(_("Exam Type"), max_length=20, choices=ExamType.choices)
    date = models.DateField(_("Exam Date"))
    max_score = models.PositiveIntegerField(_("Maximum Score"), default=100)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='created_exams')

    def __str__(self):
        return f"{self.get_type_display()} exam for {self.group.name} on {self.date}"

class ExamResult(BaseModel):
    exam = models.ForeignKey(Exam, on_delete=models.CASCADE, related_name='results')
    student = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='exam_results', limit_choices_to={'role': 'STUDENT'})
    score = models.PositiveIntegerField(_("Score"))
    grade = models.CharField(_("Grade"), max_length=5, blank=True, null=True)
    comment = models.CharField(_("Comment"), max_length=255, blank=True, null=True)

    def save(self, *args, **kwargs):
        # Bahoni avtomatik hisoblash
        percentage = (self.score / self.exam.max_score) * 100
        if percentage >= 90:
            self.grade = 'A'
        elif percentage >= 80:
            self.grade = 'B'
        elif percentage >= 70:
            self.grade = 'C'
        elif percentage >= 60:
            self.grade = 'D'
        else:
            self.grade = 'F'
        super().save(*args, **kwargs)

    class Meta:
        unique_together = ('exam', 'student')

    def __str__(self):
        return f"Result for {self.student.get_full_name()} in {self.exam}"