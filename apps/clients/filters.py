import django_filters
from .models import Client


class ClientFilter(django_filters.FilterSet):
    search = django_filters.CharFilter(method='filter_search', label='Buscar')

    def filter_search(self, queryset, name, value):
        return queryset.filter(
            __import__('django.db.models', fromlist=['Q']).Q(first_name__icontains=value) |
            __import__('django.db.models', fromlist=['Q']).Q(last_name__icontains=value) |
            __import__('django.db.models', fromlist=['Q']).Q(phone__icontains=value)
        )

    class Meta:
        model = Client
        fields = ['branch', 'search']
