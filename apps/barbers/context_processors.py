from .models import Barbershop, Barber


def barbershop_context(request):
    context = {}
    if request.user.is_authenticated:
        try:
            barber = request.user.barber_profile
            context['current_branch'] = barber.branch
            context['current_barbershop'] = barber.barbershop
        except Exception:
            pass
        if request.user.is_owner:
            context['barbershops'] = Barbershop.objects.filter(owner=request.user)
    return context
