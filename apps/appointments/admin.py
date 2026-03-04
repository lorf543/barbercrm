from django.contrib import admin
from .models import Appointment

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ['client', 'barber', 'service', 'date', 'time', 'status']
    list_filter = ['status', 'date', 'barber']
    search_fields = ['client__first_name', 'client__phone']
