from django.db import models
from apps.barbers.models import Barbershop, Branch


class Client(models.Model):
    barbershop = models.ForeignKey(
        Barbershop, on_delete=models.CASCADE, related_name='clients', verbose_name='Barbería'
    )
    branch = models.ForeignKey(
        Branch, on_delete=models.SET_NULL, null=True, blank=True,
        related_name='clients', verbose_name='Sucursal'
    )
    first_name = models.CharField('Nombre', max_length=100)
    last_name = models.CharField('Apellido', max_length=100, blank=True)
    phone = models.CharField('Teléfono', max_length=20)
    email = models.EmailField('Email', blank=True)
    notes = models.TextField('Notas', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    last_visit = models.DateField('Última visita', null=True, blank=True)

    class Meta:
        verbose_name = 'Cliente'
        verbose_name_plural = 'Clientes'
        ordering = ['first_name', 'last_name']

    def __str__(self):
        return f'{self.first_name} {self.last_name}'.strip()

    @property
    def full_name(self):
        return f'{self.first_name} {self.last_name}'.strip()

    @property
    def total_visits(self):
        return self.appointments.filter(status='completed').count()
