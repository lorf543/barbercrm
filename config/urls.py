from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.barbers.urls')),
    path('accounts/', include('allauth.urls')),
    path('appointments/', include('apps.appointments.urls')),
    path('clients/', include('apps.clients.urls')),
    path('chat/', include('apps.chat.urls')),
    path('messaging/', include('apps.messaging.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
