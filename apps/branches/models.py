from django.db import models
from django.conf import settings


class Barbershop(models.Model):
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    logo = models.ImageField(upload_to='barbershops/', blank=True, null=True)
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='barbershops')
    website = models.URLField(blank=True)
    instagram = models.CharField(max_length=100, blank=True)
    whatsapp = models.CharField(max_length=20, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Barbería'

    def __str__(self):
        return self.name


class Branch(models.Model):
    barbershop = models.ForeignKey(Barbershop, on_delete=models.CASCADE, related_name='branches')
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    city = models.CharField(max_length=100)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    is_active = models.BooleanField(default=True)
    opening_time = models.TimeField(default='08:00')
    closing_time = models.TimeField(default='20:00')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Sucursal'

    def __str__(self):
        return f"{self.barbershop.name} - {self.name}"
