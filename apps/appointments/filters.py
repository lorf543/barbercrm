import django_filters
from .models import Appointment


class AppointmentFilter(django_filters.FilterSet):
    date_from = django_filters.DateFilter(field_name='date', lookup_expr='gte', label='Desde')
    date_to = django_filters.DateFilter(field_name='date', lookup_expr='lte', label='Hasta')

    class Meta:
        model = Appointment
        fields = ['barber', 'status', 'date_from', 'date_to']
