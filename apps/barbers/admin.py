from django.contrib import admin
from .models import Barbershop, Branch, Barber, Service

@admin.register(Barbershop)
class BarbershopAdmin(admin.ModelAdmin):
    list_display = ['name', 'owner', 'phone', 'email']

@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ['name', 'barbershop', 'city', 'is_active']
    list_filter = ['is_active', 'barbershop']

@admin.register(Barber)
class BarberAdmin(admin.ModelAdmin):
    list_display = ['user', 'branch', 'specialty', 'is_active']
    list_filter = ['is_active', 'branch']

@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'barbershop', 'price', 'duration_minutes', 'is_active']
