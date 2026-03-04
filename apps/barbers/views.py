from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Barber

@login_required
def barber_list(request):
    barbers = Barber.objects.filter(branch__barbershop__owner=request.user)
    return render(request, 'barbers/list.html', {'barbers': barbers})
