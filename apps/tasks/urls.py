# apps/tasks/urls.py

from rest_framework import routers
from .views import StaffTaskViewSet

router = routers.DefaultRouter()
router.register(r'tasks', StaffTaskViewSet, basename='tasks')

urlpatterns = router.urls