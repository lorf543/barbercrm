from django import forms
from .models import Barbershop, Branch, Service, Barber


class BarbershopForm(forms.ModelForm):
    class Meta:
        model = Barbershop
        fields = ['name', 'logo', 'description', 'phone', 'email', 'website', 'instagram']


class BranchForm(forms.ModelForm):
    class Meta:
        model = Branch
        fields = ['name', 'address', 'city', 'phone', 'opens_at', 'closes_at', 'is_active']
        widgets = {
            'opens_at': forms.TimeInput(attrs={'type': 'time'}),
            'closes_at': forms.TimeInput(attrs={'type': 'time'}),
        }


class ServiceForm(forms.ModelForm):
    class Meta:
        model = Service
        fields = ['name', 'description', 'duration_minutes', 'price', 'is_active']


class BarberForm(forms.ModelForm):
    class Meta:
        model = Barber
        fields = ['branch', 'specialty', 'is_active']
