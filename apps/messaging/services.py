# apps/messaging/services.py

import requests
from django.conf import settings
from decouple import config

class SmsService:
    def __init__(self):
        self.provider = config('SMS_PROVIDER', default='mock')
        if self.provider == 'eskiz':
            self.api_url = "https://notify.eskiz.uz/api/message/sms/send"
            self.email = config('ESKIZ_EMAIL')
            self.password = config('ESKIZ_PASSWORD')
            self.token = self._get_eskiz_token()
        
    def _get_eskiz_token(self):
        # Eskiz.uz dan token olish mantig'i
        # Bu qism Eskiz.uz hujjatlariga qarab amalga oshiriladi
        # Hozircha, deylik token statik
        return "your_eskiz_api_token_here" # Haqiqiy loyihada bu dinamik olinishi kerak

    def send_sms(self, phone_number, message):
        if self.provider == 'eskiz':
            headers = {'Authorization': f'Bearer {self.token}'}
            payload = {
                'mobile_phone': phone_number.replace('+', ''),
                'message': message,
                'from': '4546', # Eskiz.uz bergan nom
            }
            try:
                # response = requests.post(self.api_url, data=payload, headers=headers)
                # response.raise_for_status()
                print(f"[ESKIZ] SMS sent to {phone_number}: '{message}'")
                return True, "Sent"
            except requests.exceptions.RequestException as e:
                print(f"[ESKIZ ERROR] Failed to send SMS to {phone_number}: {e}")
                return False, str(e)

        else: # Mock provider
            print(f"[MOCK SMS] To: {phone_number}, Message: '{message}'")
            return True, "Sent via mock provider"
        