from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required
def broadcast_list(request):
    return render(request, 'broadcasts/list.html', {})
