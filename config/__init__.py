# config/__init__.py

# Celery ilovasi Django ishga tushganda har doim import qilinishini ta'minlash
from .celery import app as celery_app

__all__ = ('celery_app',)