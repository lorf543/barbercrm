import uuid
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.template.loader import render_to_string
from django.utils import timezone
from .models import ChatSession, ChatMessage
from apps.barbers.models import Barbershop, Branch, Barber, Service


def get_or_create_session(request, barbershop_id):
    key = f'chat_{barbershop_id}'
    session_key = request.session.get(key)
    barbershop = get_object_or_404(Barbershop, pk=barbershop_id)

    if session_key:
        try:
            session = ChatSession.objects.get(session_key=session_key)
            return session, barbershop
        except ChatSession.DoesNotExist:
            pass

    session_key = str(uuid.uuid4())
    request.session[key] = session_key
    session = ChatSession.objects.create(
        barbershop=barbershop,
        session_key=session_key,
        state=ChatSession.STATE_START
    )
    _add_bot_msg(session, f'¡Bienvenido a {barbershop.name}! 👋 ¿Qué deseas hacer?')
    return session, barbershop


def _add_bot_msg(session, text):
    return ChatMessage.objects.create(session=session, sender='bot', text=text)


def _add_user_msg(session, text):
    return ChatMessage.objects.create(session=session, sender='user', text=text)


def _render_chat(session, extra_ctx=None):
    ctx = {'session': session, 'messages': session.messages.all()}
    ctx.update(_get_options(session))
    if extra_ctx:
        ctx.update(extra_ctx)
    return render_to_string('chat/chat_inner.html', ctx)


def _get_options(session):
    """Return button options based on current state."""
    state = session.state
    opts = []

    if state == ChatSession.STATE_START:
        opts = [
            {'value': 'book', 'label': '📅 Reservar cita'},
            {'value': 'hours', 'label': '🕐 Ver horarios'},
            {'value': 'services', 'label': '✂️ Ver servicios'},
        ]
    elif state == ChatSession.STATE_SELECT_BRANCH:
        branches = Branch.objects.filter(barbershop=session.barbershop, is_active=True)
        opts = [{'value': str(b.id), 'label': b.name} for b in branches]
    elif state == ChatSession.STATE_SELECT_BARBER:
        barbers = Barber.objects.filter(branch=session.selected_branch, is_active=True)
        opts = [{'value': str(b.id), 'label': b.full_name} for b in barbers]
        opts.append({'value': 'any', 'label': '🎲 Cualquier barbero'})
    elif state == ChatSession.STATE_SELECT_SERVICE:
        services = Service.objects.filter(barbershop=session.barbershop, is_active=True)
        opts = [{'value': str(s.id), 'label': f'{s.name} – RD${s.price} ({s.duration_minutes}min)'} for s in services]
    elif state == ChatSession.STATE_SELECT_DATE:
        today = timezone.now().date()
        opts = []
        for i in range(7):
            d = today + timezone.timedelta(days=i)
            if d.weekday() < 6:  # Mon–Sat
                opts.append({'value': str(d), 'label': d.strftime('%A %d de %B')})
    elif state == ChatSession.STATE_CONFIRM:
        opts = [
            {'value': 'confirm', 'label': '✅ Confirmar cita'},
            {'value': 'restart', 'label': '🔄 Empezar de nuevo'},
        ]

    return {'options': opts, 'show_input': state == ChatSession.STATE_ENTER_INFO}


def chat_widget(request, barbershop_id):
    """Initial widget load."""
    session, barbershop = get_or_create_session(request, barbershop_id)
    ctx = {'session': session, 'messages': session.messages.all(), 'barbershop': barbershop}
    ctx.update(_get_options(session))
    return HttpResponse(render_to_string('chat/chat_widget.html', ctx))


def chat_action(request, barbershop_id):
    """Handle a button click or text input."""
    if request.method != 'POST':
        return HttpResponse('')

    session, barbershop = get_or_create_session(request, barbershop_id)
    value = request.POST.get('value', '').strip()
    state = session.state

    if state == ChatSession.STATE_START:
        if value == 'book':
            _add_user_msg(session, 'Reservar cita')
            session.state = ChatSession.STATE_SELECT_BRANCH
            _add_bot_msg(session, '¿En qué sucursal prefieres?')
        elif value == 'hours':
            _add_user_msg(session, 'Ver horarios')
            branch = Branch.objects.filter(barbershop=session.barbershop, is_active=True).first()
            if branch:
                _add_bot_msg(session, f'Horario: {branch.opens_at.strftime("%I:%M %p")} a {branch.closes_at.strftime("%I:%M %p")}, Lun–Sáb.')
            else:
                _add_bot_msg(session, 'Lunes a sábado de 8:00 AM a 8:00 PM.')
        elif value == 'services':
            _add_user_msg(session, 'Ver servicios')
            services = Service.objects.filter(barbershop=session.barbershop, is_active=True)
            if services.exists():
                lines = '\n'.join([f'• {s.name}: RD${s.price}' for s in services])
                _add_bot_msg(session, f'Nuestros servicios:\n{lines}')
            else:
                _add_bot_msg(session, 'Por el momento no hay servicios registrados.')

    elif state == ChatSession.STATE_SELECT_BRANCH:
        branch = get_object_or_404(Branch, pk=value)
        _add_user_msg(session, branch.name)
        session.selected_branch = branch
        session.state = ChatSession.STATE_SELECT_BARBER
        _add_bot_msg(session, '¿Con qué barbero deseas tu cita?')

    elif state == ChatSession.STATE_SELECT_BARBER:
        if value == 'any':
            _add_user_msg(session, 'Cualquier barbero')
            session.selected_barber = None
        else:
            barber = get_object_or_404(Barber, pk=value)
            _add_user_msg(session, barber.full_name)
            session.selected_barber = barber
        session.state = ChatSession.STATE_SELECT_SERVICE
        _add_bot_msg(session, '¿Qué servicio deseas?')

    elif state == ChatSession.STATE_SELECT_SERVICE:
        service = get_object_or_404(Service, pk=value)
        _add_user_msg(session, service.name)
        session.selected_service = service
        session.state = ChatSession.STATE_SELECT_DATE
        _add_bot_msg(session, '¿Qué día prefieres?')

    elif state == ChatSession.STATE_SELECT_DATE:
        from datetime import date
        selected_date = date.fromisoformat(value)
        _add_user_msg(session, selected_date.strftime('%A %d de %B'))
        session.selected_date = selected_date
        session.state = ChatSession.STATE_ENTER_INFO
        _add_bot_msg(session, 'Perfecto. Por favor escribe tu nombre y teléfono separados por coma.\nEjemplo: Juan Pérez, 809-555-0000')

    elif state == ChatSession.STATE_ENTER_INFO:
        parts = value.split(',', 1)
        if len(parts) == 2:
            name = parts[0].strip()
            phone = parts[1].strip()
            _add_user_msg(session, value)
            session.visitor_name = name
            session.visitor_phone = phone
            session.state = ChatSession.STATE_CONFIRM
            barber_name = session.selected_barber.full_name if session.selected_barber else 'Primer disponible'
            _add_bot_msg(session,
                f'✅ Resumen de tu cita:\n'
                f'• Sucursal: {session.selected_branch.name}\n'
                f'• Barbero: {barber_name}\n'
                f'• Servicio: {session.selected_service.name}\n'
                f'• Día: {session.selected_date.strftime("%A %d de %B")}\n'
                f'• Nombre: {name}\n'
                f'• Teléfono: {phone}\n\n'
                f'¿Confirmamos?'
            )
        else:
            _add_bot_msg(session, 'Por favor escribe nombre y teléfono separados por una coma. Ejemplo: Juan, 809-555-0000')

    elif state == ChatSession.STATE_CONFIRM:
        if value == 'confirm':
            _add_user_msg(session, 'Confirmar cita')
            _book_appointment(session)
            session.state = ChatSession.STATE_DONE
            _add_bot_msg(session, f'🎉 ¡Cita reservada! Nos vemos el {session.selected_date.strftime("%d de %B")}. ¡Hasta pronto!')
        elif value == 'restart':
            _add_user_msg(session, 'Empezar de nuevo')
            session.state = ChatSession.STATE_START
            session.selected_branch = None
            session.selected_barber = None
            session.selected_service = None
            session.selected_date = None
            session.visitor_name = ''
            session.visitor_phone = ''
            _add_bot_msg(session, '¡De nuevo! ¿Qué deseas hacer?')

    session.save()
    return HttpResponse(_render_chat(session))


def _book_appointment(session):
    """Create appointment and client from chat session."""
    from apps.clients.models import Client
    from apps.appointments.models import Appointment

    client, _ = Client.objects.get_or_create(
        barbershop=session.barbershop,
        phone=session.visitor_phone,
        defaults={
            'first_name': session.visitor_name,
            'branch': session.selected_branch,
        }
    )

    barber = session.selected_barber
    if not barber:
        barber = Barber.objects.filter(branch=session.selected_branch, is_active=True).first()

    appt = Appointment.objects.create(
        client=client,
        barber=barber,
        service=session.selected_service,
        date=session.selected_date,
        time=session.selected_branch.opens_at,
        status=Appointment.STATUS_PENDING,
        source='chat',
    )
    session.appointment = appt
