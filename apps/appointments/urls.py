from django.urls import path
from . import views

urlpatterns = [
    path('', views.AppointmentListView.as_view(), name='appointment-list'),
    path('new/', views.AppointmentCreateView.as_view(), name='appointment-create'),
    path('<int:pk>/edit/', views.AppointmentUpdateView.as_view(), name='appointment-edit'),
    path('<int:pk>/status/', views.appointment_status_update, name='appointment-status'),
    path('today/', views.today_appointments_htmx, name='appointments-today'),
]
