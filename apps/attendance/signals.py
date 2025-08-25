# apps/attendance/signals.py

from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils import timezone

from apps.attendance.models import AttendanceRecord
from apps.messaging.models import SmsLog, SmsTemplate
from apps.messaging.tasks import send_sms_task

@receiver(post_save, sender=AttendanceRecord)
def send_sms_on_absence(sender, instance, created, **kwargs):
    """
    Agar o'quvchi sababsiz dars qoldirsa, ota-onasiga SMS yuborish.
    """
    if instance.status == AttendanceRecord.Status.ABSENT:
        try:
            template = SmsTemplate.objects.get(code='UNEXCUSED_ABSENCE')
            student_profile = instance.student.student_profile
            
            if not student_profile or not student_profile.parent_phone:
                return # Agar ota-ona telefoni bo'lmasa, chiqib ketamiz

            message = template.text.format(
                student_name=instance.student.get_full_name(),
                group_name=instance.session.group.name,
                date=timezone.now().strftime('%d-%m-%Y')
            )
            
            # SMS yuborishdan oldin log yaratamiz
            log = SmsLog.objects.create(
                recipient_phone=student_profile.parent_phone,
                message=message,
                status=SmsLog.Status.PENDING
            )
            
            # Vazifani Celery'ga navbatga qo'yamiz
            send_sms_task.delay(
                phone_number=student_profile.parent_phone,
                message=message,
                log_id=str(log.id)
            )

        except SmsTemplate.DoesNotExist:
            # Agar shablon topilmasa, hech narsa qilmaymiz
            pass