
# config/urls.py

from django.contrib import admin
from django.urls import path, include
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView
from django.conf import settings
from django.conf.urls.static import static

...
from django.urls import re_path
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenVerifyView,
)

...

schema_view = get_schema_view(
   openapi.Info(
      title="CRM API",
      default_version='v1',
      description="Test description",
      terms_of_service="https://www.google.com/policies/terms/",
      contact=openapi.Contact(email="contact@snippets.local"),
      license=openapi.License(name="BSD License"),
   ),
   public=True,
   permission_classes=(permissions.AllowAny,),
)


urlpatterns = [
    path('admin/', admin.site.urls),
    
    # API base url
    path('api/', include([
        path('accounts/', include('apps.accounts.urls')),
        path('courses/', include('apps.courses.urls')), # QO'SHILDI
        path('rooms/', include('apps.rooms.urls')),   # QO'SHILDI
        path('groups/', include('apps.groups.urls')),  # QO'SHILDI
        path('schedules/', include('apps.schedules.urls')), # QO'SHILDI
        path('payments/', include('apps.payments.urls')),  # QO'SHILDI
        path('', include('apps.attendance.urls')), # QO'SHILDI
        path('', include('apps.exams.urls')),     # QO'SHILDI

        
        # JWT Token URLs
        path('token/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
        path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
        path('token/verify/', TokenVerifyView.as_view(), name='token_verify'),
    ])),

    # Swagger/OpenAPI urls
   path('swagger<format>/', schema_view.without_ui(cache_timeout=0), name='schema-json'),
   path('', schema_view.with_ui('swagger', cache_timeout=0), name='schema-swagger-ui'),
   path('redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='schema-redoc'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)