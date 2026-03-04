from django.db import models
from django.conf import settings


class Barbershop(models.Model):
    name = models.CharField('Nombre', max_length=100)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='owned_barbershops',
        verbose_name='Dueño',
    )
    logo = models.ImageField('Logo', upload_to='barbershops/', blank=True, null=True)
    description = models.TextField('Descripción', blank=True)
    website = models.URLField('Sitio web', blank=True)
    instagram = models.CharField('Instagram', max_length=100, blank=True)
    phone = models.CharField('Teléfono', max_length=20, blank=True)
    email = models.EmailField('Email', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Barbería'
        verbose_name_plural = 'Barberías'

    def __str__(self):
        return self.name


class Branch(models.Model):
    barbershop = models.ForeignKey(
        Barbershop, on_delete=models.CASCADE, related_name='branches', verbose_name='Barbería'
    )
    name = models.CharField('Nombre', max_length=100)
    address = models.CharField('Dirección', max_length=255)
    city = models.CharField('Ciudad', max_length=100)
    phone = models.CharField('Teléfono', max_length=20, blank=True)
    is_active = models.BooleanField('Activa', default=True)
    opens_at = models.TimeField('Abre a las', default='08:00')
    closes_at = models.TimeField('Cierra a las', default='20:00')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Sucursal'
        verbose_name_plural = 'Sucursales'

    def __str__(self):
        return f'{self.barbershop.name} – {self.name}'


class Barber(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='barber_profile',
        verbose_name='Usuario',
    )
    branch = models.ForeignKey(
        Branch, on_delete=models.SET_NULL, null=True, related_name='barbers', verbose_name='Sucursal'
    )
    specialty = models.CharField('Especialidad', max_length=100, blank=True)
    is_active = models.BooleanField('Activo', default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Barbero'
        verbose_name_plural = 'Barberos'

    def __str__(self):
        return str(self.user)

    @property
    def full_name(self):
        return self.user.get_full_name() or self.user.email

    @property
    def barbershop(self):
        return self.branch.barbershop if self.branch else None


class Service(models.Model):
    barbershop = models.ForeignKey(
        Barbershop, on_delete=models.CASCADE, related_name='services', verbose_name='Barbería'
    )
    name = models.CharField('Nombre', max_length=100)
    description = models.TextField('Descripción', blank=True)
    duration_minutes = models.PositiveIntegerField('Duración (min)', default=30)
    price = models.DecimalField('Precio', max_digits=8, decimal_places=2)
    is_active = models.BooleanField('Activo', default=True)

    class Meta:
        verbose_name = 'Servicio'
        verbose_name_plural = 'Servicios'
        ordering = ['name']

    def __str__(self):
        return f'{self.name} – RD${self.price}'
