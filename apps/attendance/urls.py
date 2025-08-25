from rest_framework.routers import DefaultRouter
from .views import AttendanceSessionViewSet
router = DefaultRouter()
router.register(r'attendance-sessions', AttendanceSessionViewSet)
urlpatterns = router.urls