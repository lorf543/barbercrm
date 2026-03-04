from django.db import models
from apps.barbershop.models import Barbershop, Branch
from apps.clients.models import Client


class Broadcast(models.Model):
    STATUS_DRAFT = 'draft'
    STATUS_SENT = 'sent'
    STATUSES = [(STATUS_DRAFT, 'Borrador'), (STATUS_SENT, 'Enviado')]

    CHANNEL_SMS = 'sms'
    CHANNEL_WHATSAPP = 'whatsapp'
    CHANNELS = [(CHANNEL_SMS, 'SMS'), (CHANNEL_WHATSAPP, 'WhatsApp')]

    barbershop = models.ForeignKey(Barbershop, on_delete=models.CASCADE, related_name='broadcasts')
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, blank=True)
    subject = models.CharField('Asunto', max_length=200)
    message = models.TextField('Mensaje')
    channel = models.CharField('Canal', max_length=20, choices=CHANNELS, default=CHANNEL_WHATSAPP)
    status = models.CharField('Estado', max_length=20, choices=STATUSES, default=STATUS_DRAFT)
    recipients_count = models.PositiveIntegerField('Destinatarios', default=0)
    created_by = models.ForeignKey(
        'accounts.User', on_delete=models.SET_NULL, null=True, related_name='broadcasts'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    sent_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = 'Envío masivo'
        verbose_name_plural = 'Envíos masivos'
        ordering = ['-created_at']

    def __str__(self):
        return self.subject
