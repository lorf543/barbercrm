from django.views.generic import ListView, CreateView, UpdateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.utils import timezone
from .models import Appointment
from .forms import AppointmentForm, AppointmentStatusForm
from .filters import AppointmentFilter


class AppointmentListView(LoginRequiredMixin, ListView):
    model = Appointment
    template_name = 'appointments/appointment_list.html'
    context_object_name = 'appointments'
    paginate_by = 25

    def get_queryset(self):
        if self.request.user.is_owner:
            from apps.barbershop.models import Barber, Barbershop
            barbershop = Barbershop.objects.filter(owner=self.request.user).first()
            qs = Appointment.objects.filter(
                barber__branch__barbershop=barbershop
            ).select_related('client', 'barber__user', 'service')
        else:
            try:
                qs = Appointment.objects.filter(
                    barber=self.request.user.barber_profile
                ).select_related('client', 'service')
            except Exception:
                qs = Appointment.objects.none()
        self.filterset = AppointmentFilter(self.request.GET, queryset=qs)
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['filter'] = self.filterset
        ctx['today'] = timezone.now().date()
        return ctx


class AppointmentCreateView(LoginRequiredMixin, CreateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'appointments/appointment_form.html'
    success_url = reverse_lazy('appointment-list')

    def get_form(self, form_class=None):
        form = AppointmentForm(user=self.request.user, **self.get_form_kwargs())
        return form


class AppointmentUpdateView(LoginRequiredMixin, UpdateView):
    model = Appointment
    form_class = AppointmentForm
    template_name = 'appointments/appointment_form.html'
    success_url = reverse_lazy('appointment-list')

    def get_form(self, form_class=None):
        return AppointmentForm(user=self.request.user, **self.get_form_kwargs())


def appointment_status_update(request, pk):
    """HTMX view to update appointment status inline."""
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        form = AppointmentStatusForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            if appointment.status == 'completed':
                from apps.clients.models import Client
                Client.objects.filter(pk=appointment.client_id).update(
                    last_visit=appointment.date
                )
    from django.template.loader import render_to_string
    html = render_to_string('partials/appointment_status_badge.html', {'appointment': appointment})
    return HttpResponse(html)


def today_appointments_htmx(request):
    """HTMX partial for today's appointments."""
    today = timezone.now().date()
    if request.user.is_owner:
        from apps.barbershop.models import Barbershop
        barbershop = Barbershop.objects.filter(owner=request.user).first()
        appointments = Appointment.objects.filter(
            barber__branch__barbershop=barbershop, date=today
        ).select_related('client', 'barber__user', 'service').order_by('time')
    else:
        try:
            appointments = Appointment.objects.filter(
                barber=request.user.barber_profile, date=today
            ).select_related('client', 'service').order_by('time')
        except Exception:
            appointments = Appointment.objects.none()

    from django.template.loader import render_to_string
    html = render_to_string('partials/today_appointments.html', {'appointments': appointments})
    return HttpResponse(html)
