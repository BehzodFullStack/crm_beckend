# apps/messaging/tasks.py

from celery import shared_task
from .services import SmsService
from .models import SmsLog, SmsTemplate

@shared_task(bind=True, default_retry_delay=60, max_retries=3)
def send_sms_task(self, phone_number, message, log_id=None):
    try:
        service = SmsService()
        success, response = service.send_sms(phone_number, message)
        
        if log_id:
            log = SmsLog.objects.get(id=log_id)
            log.status = SmsLog.Status.SENT if success else SmsLog.Status.FAILED
            log.provider_id = str(response)
            log.save()
        
        if not success:
            raise Exception("SMS provider failed")
            
    except Exception as exc:
        # Qayta urinish (retry)
        self.retry(exc=exc)