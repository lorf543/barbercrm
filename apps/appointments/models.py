from django.db import models
from apps.barbers.models import Barber, Service
from apps.clients.models import Client


class Appointment(models.Model):
    STATUS_PENDING = 'pending'
    STATUS_CONFIRMED = 'confirmed'
    STATUS_COMPLETED = 'completed'
    STATUS_CANCELLED = 'cancelled'
    STATUS_NO_SHOW = 'no_show'

    STATUSES = [
        (STATUS_PENDING, 'Pendiente'),
        (STATUS_CONFIRMED, 'Confirmada'),
        (STATUS_COMPLETED, 'Completada'),
        (STATUS_CANCELLED, 'Cancelada'),
        (STATUS_NO_SHOW, 'No se presentó'),
    ]

    client = models.ForeignKey(
        Client, on_delete=models.CASCADE, related_name='appointments', verbose_name='Cliente'
    )
    barber = models.ForeignKey(
        Barber, on_delete=models.CASCADE, related_name='appointments', verbose_name='Barbero'
    )
    service = models.ForeignKey(
        Service, on_delete=models.SET_NULL, null=True, related_name='appointments', verbose_name='Servicio'
    )
    date = models.DateField('Fecha')
    time = models.TimeField('Hora')
    status = models.CharField('Estado', max_length=20, choices=STATUSES, default=STATUS_PENDING)
    notes = models.TextField('Notas', blank=True)
    source = models.CharField('Origen', max_length=20, default='manual',
                              choices=[('manual', 'Manual'), ('chat', 'Chat'), ('whatsapp', 'WhatsApp')])
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Cita'
        verbose_name_plural = 'Citas'
        ordering = ['-date', '-time']

    def __str__(self):
        return f'{self.client} – {self.date} {self.time}'

    @property
    def status_badge_class(self):
        return {
            'pending': 'badge-warning',
            'confirmed': 'badge-info',
            'completed': 'badge-success',
            'cancelled': 'badge-error',
            'no_show': 'badge-ghost',
        }.get(self.status, 'badge-ghost')
