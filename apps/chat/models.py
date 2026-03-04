from django.db import models
from apps.barbers.models import Barbershop, Branch, Barber, Service
from apps.clients.models import Client


class ChatSession(models.Model):
    """A chat session between a visitor and the bot."""
    STATE_START = 'start'
    STATE_SELECT_BRANCH = 'select_branch'
    STATE_SELECT_BARBER = 'select_barber'
    STATE_SELECT_SERVICE = 'select_service'
    STATE_SELECT_DATE = 'select_date'
    STATE_ENTER_INFO = 'enter_info'
    STATE_CONFIRM = 'confirm'
    STATE_DONE = 'done'

    STATES = [
        (STATE_START, 'Inicio'),
        (STATE_SELECT_BRANCH, 'Seleccionar sucursal'),
        (STATE_SELECT_BARBER, 'Seleccionar barbero'),
        (STATE_SELECT_SERVICE, 'Seleccionar servicio'),
        (STATE_SELECT_DATE, 'Seleccionar fecha'),
        (STATE_ENTER_INFO, 'Ingresar datos'),
        (STATE_CONFIRM, 'Confirmar'),
        (STATE_DONE, 'Completado'),
    ]

    barbershop = models.ForeignKey(Barbershop, on_delete=models.CASCADE, related_name='chat_sessions')
    session_key = models.CharField(max_length=64, unique=True)
    state = models.CharField(max_length=30, choices=STATES, default=STATE_START)

    # Selections made during chat
    selected_branch = models.ForeignKey(Branch, null=True, blank=True, on_delete=models.SET_NULL)
    selected_barber = models.ForeignKey(Barber, null=True, blank=True, on_delete=models.SET_NULL)
    selected_service = models.ForeignKey(Service, null=True, blank=True, on_delete=models.SET_NULL)
    selected_date = models.DateField(null=True, blank=True)
    selected_time = models.TimeField(null=True, blank=True)

    # Client info collected
    visitor_name = models.CharField(max_length=100, blank=True)
    visitor_phone = models.CharField(max_length=20, blank=True)

    # Resulting appointment
    appointment = models.OneToOneField(
        'appointments.Appointment', null=True, blank=True, on_delete=models.SET_NULL,
        related_name='chat_session'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Sesión de chat'
        verbose_name_plural = 'Sesiones de chat'

    def __str__(self):
        return f'Chat {self.session_key[:8]} – {self.state}'


class ChatMessage(models.Model):
    SENDER_BOT = 'bot'
    SENDER_USER = 'user'
    SENDERS = [(SENDER_BOT, 'Bot'), (SENDER_USER, 'Usuario')]

    session = models.ForeignKey(ChatSession, on_delete=models.CASCADE, related_name='messages')
    sender = models.CharField(max_length=10, choices=SENDERS)
    text = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']
        verbose_name = 'Mensaje de chat'

    def __str__(self):
        return f'[{self.sender}] {self.text[:50]}'
