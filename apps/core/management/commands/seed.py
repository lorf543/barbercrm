from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from apps.branches.models import Barbershop, Branch
from apps.barbers.models import Barber, Service, Schedule
from apps.clients.models import Client
from apps.appointments.models import Appointment
import datetime

User = get_user_model()


class Command(BaseCommand):
    help = 'Crea datos de prueba para desarrollo'

    def handle(self, *args, **kwargs):
        self.stdout.write('🪒 Creando datos de prueba...')

        # Owner
        owner, _ = User.objects.get_or_create(
            email='owner@barberia.com',
            defaults={
                'username': 'owner',
                'first_name': 'Carlos',
                'last_name': 'Rodríguez',
                'role': 'owner',
            }
        )
        owner.set_password('demo1234')
        owner.save()
        self.stdout.write(f'  ✓ Dueño: {owner.email} / demo1234')

        # Barbershop
        shop, _ = Barbershop.objects.get_or_create(
            slug='elite-barbers',
            defaults={
                'name': 'Elite Barbers',
                'description': 'La mejor barbería de la ciudad',
                'owner': owner,
                'instagram': '@elitebarbers',
                'whatsapp': '+18095550000',
            }
        )

        # Branch
        branch, _ = Branch.objects.get_or_create(
            barbershop=shop,
            name='Sucursal Centro',
            defaults={
                'address': 'Calle Principal #123',
                'city': 'Santo Domingo',
                'phone': '+18095550001',
            }
        )
        self.stdout.write(f'  ✓ Sucursal: {branch}')

        # Services
        services_data = [
            ('Corte clásico', 350, 30),
            ('Corte + Barba', 500, 45),
            ('Afeitado', 250, 20),
            ('Fade', 400, 40),
        ]
        services = []
        for name, price, duration in services_data:
            s, _ = Service.objects.get_or_create(
                branch=branch, name=name,
                defaults={'price': price, 'duration_minutes': duration}
            )
            services.append(s)
        self.stdout.write(f'  ✓ {len(services)} servicios creados')

        # Barbers
        barbers_data = [
            ('barber1@barberia.com', 'Miguel', 'Santos'),
            ('barber2@barberia.com', 'Luis', 'Méndez'),
        ]
        barbers = []
        for email, first, last in barbers_data:
            u, _ = User.objects.get_or_create(
                email=email,
                defaults={
                    'username': email.split('@')[0],
                    'first_name': first,
                    'last_name': last,
                    'role': 'barber',
                }
            )
            u.set_password('demo1234')
            u.save()
            b, _ = Barber.objects.get_or_create(user=u, defaults={'branch': branch})
            b.services.set(services)
            barbers.append(b)
        self.stdout.write(f'  ✓ {len(barbers)} barberos (password: demo1234)')

        # Clients
        clients_data = [
            ('Pedro García', '+18095551001', 'pedro@email.com'),
            ('Juan Martínez', '+18095551002', ''),
            ('Roberto Díaz', '+18095551003', 'roberto@email.com'),
            ('Andrés López', '+18095551004', ''),
        ]
        clients = []
        for name, phone, email in clients_data:
            c, _ = Client.objects.get_or_create(
                phone=phone,
                defaults={'name': name, 'email': email, 'branch': branch}
            )
            clients.append(c)
        self.stdout.write(f'  ✓ {len(clients)} clientes')

        # Appointments for today
        today = datetime.date.today()
        appt_data = [
            (clients[0], barbers[0], services[0], '09:00', 'confirmed'),
            (clients[1], barbers[0], services[1], '10:00', 'pending'),
            (clients[2], barbers[1], services[3], '11:00', 'confirmed'),
            (clients[3], barbers[1], services[2], '14:00', 'pending'),
        ]
        for client, barber, service, time_str, status in appt_data:
            h, m = map(int, time_str.split(':'))
            Appointment.objects.get_or_create(
                client=client,
                barber=barber,
                date=today,
                time=datetime.time(h, m),
                defaults={
                    'service': service,
                    'branch': branch,
                    'status': status,
                    'source': 'manual',
                }
            )
        self.stdout.write(f'  ✓ {len(appt_data)} citas para hoy')

        self.stdout.write(self.style.SUCCESS('\n✅ Datos creados exitosamente!'))
        self.stdout.write('\n📋 Credenciales:')
        self.stdout.write('  Dueño:   owner@barberia.com / demo1234')
        self.stdout.write('  Barbero: barber1@barberia.com / demo1234')
        self.stdout.write('  URL:     http://localhost:8000')
