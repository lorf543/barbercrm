from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    ROLE_OWNER = 'owner'
    ROLE_MANAGER = 'manager'
    ROLE_BARBER = 'barber'
    ROLES = [
        (ROLE_OWNER, 'Dueño'),
        (ROLE_MANAGER, 'Gerente'),
        (ROLE_BARBER, 'Barbero'),
    ]

    role = models.CharField('Rol', max_length=20, choices=ROLES, default=ROLE_BARBER)
    phone = models.CharField('Teléfono', max_length=20, blank=True)
    avatar = models.ImageField('Avatar', upload_to='avatars/', blank=True, null=True)
    bio = models.TextField('Biografía', blank=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    class Meta:
        verbose_name = 'Usuario'
        verbose_name_plural = 'Usuarios'

    def __str__(self):
        return self.get_full_name() or self.email

    @property
    def is_owner(self): return self.role == self.ROLE_OWNER
    @property
    def is_manager(self): return self.role == self.ROLE_MANAGER
    @property
    def is_barber(self): return self.role == self.ROLE_BARBER
    @property
    def can_manage(self): return self.role in [self.ROLE_OWNER, self.ROLE_MANAGER]
