from django import forms
from .models import Appointment
from apps.barbers.models import Barber, Service


class AppointmentForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['client', 'barber', 'service', 'date', 'time', 'notes']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
            'time': forms.TimeInput(attrs={'type': 'time'}),
            'notes': forms.Textarea(attrs={'rows': 2}),
        }

    def __init__(self, user=None, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if user:
            if user.is_owner:
                from apps.clients.models import Client
                from apps.barbershop.models import Barbershop
                barbershop = Barbershop.objects.filter(owner=user).first()
                self.fields['client'].queryset = Client.objects.filter(barbershop=barbershop)
                self.fields['barber'].queryset = Barber.objects.filter(
                    branch__barbershop=barbershop, is_active=True
                )
                self.fields['service'].queryset = Service.objects.filter(
                    barbershop=barbershop, is_active=True
                )
            else:
                try:
                    from apps.clients.models import Client
                    branch = user.barber_profile.branch
                    self.fields['client'].queryset = Client.objects.filter(branch=branch)
                    self.fields['barber'].queryset = Barber.objects.filter(
                        branch=branch, is_active=True
                    )
                    self.fields['service'].queryset = Service.objects.filter(
                        barbershop=user.barber_profile.barbershop, is_active=True
                    )
                except Exception:
                    pass


class AppointmentStatusForm(forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['status']
