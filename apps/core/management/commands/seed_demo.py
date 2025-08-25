# apps/core/management/commands/seed_demo.py

from django.core.management.base import BaseCommand
from apps.accounts.models import User
from apps.courses.models import Course
# ... boshqa modellarni import qiling

class Command(BaseCommand):
    help = 'Seeds the database with initial demo data.'

    def handle(self, *args, **options):
        self.stdout.write('Seeding data...')
        
        # SuperAdmin yaratish
        if not User.objects.filter(username='superadmin').exists():
            User.objects.create_superuser('superadmin', 'admin@example.com', 'admin123')
        
        # O'qituvchi yaratish
        teacher, _ = User.objects.get_or_create(
            username='teacher1',
            defaults={
                'first_name': 'Eshmat',
                'last_name': 'Toshmatov',
                'role': User.Role.TEACHER,
                'phone': '+998901112233'
            }
        )
        
        # Kurs yaratish
        course, _ = Course.objects.get_or_create(
            slug='python-backend',
            defaults={
                'title': 'Python Backend',
                'price_monthly': 1000000,
                'duration_months': 6
            }
        )

        # SMS Shablonini yaratish
        from apps.messaging.models import SmsTemplate
        SmsTemplate.objects.get_or_create(
            code='UNEXCUSED_ABSENCE',
            defaults={
                'text': "Hurmatli ota-ona, farzandingiz {student_name} {date} sanasida {group_name} guruhidagi darsga kelmadi."
            }
        )
        
        self.stdout.write(self.style.SUCCESS('Successfully seeded data.'))