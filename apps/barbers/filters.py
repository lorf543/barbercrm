import django_filters
from .models import Branch, Barber


class BranchFilter(django_filters.FilterSet):
    class Meta:
        model = Branch
        fields = {'city': ['icontains'], 'is_active': ['exact']}


class BarberFilter(django_filters.FilterSet):
    class Meta:
        model = Barber
        fields = {'branch': ['exact'], 'is_active': ['exact']}
