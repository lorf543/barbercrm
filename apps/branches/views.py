from django.shortcuts import render
from django.contrib.auth.decorators import login_required


@login_required
def branch_list(request):
    from apps.branches.models import Branch
    branches = Branch.objects.filter(barbershop__owner=request.user)
    return render(request, 'branches/list.html', {'branches': branches})
