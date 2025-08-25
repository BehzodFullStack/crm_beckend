# config/celery.py

import os
from celery import Celery

# Django sozlamalarini Celery uchun standart sifatida o'rnatish
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

app = Celery('config')

# Sozlamalarni Django'ning settings.py faylidan o'qish
app.config_from_object('django.conf:settings', namespace='CELERY')

# Barcha ro'yxatdan o'tgan Django ilovalaridagi tasks.py fayllarini avtomatik topish
app.autodiscover_tasks()