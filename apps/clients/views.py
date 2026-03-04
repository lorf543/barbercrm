from django.views.generic import ListView, CreateView, UpdateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.http import HttpResponse
from .models import Client
from .forms import ClientForm
from .filters import ClientFilter
from apps.barbers.models import Barbershop, Branch


class ClientListView(LoginRequiredMixin, ListView):
    model = Client
    template_name = 'clients/client_list.html'
    context_object_name = 'clients'
    paginate_by = 20

    def get_queryset(self):
        if self.request.user.is_owner:
            qs = Client.objects.filter(barbershop__owner=self.request.user)
        else:
            try:
                qs = Client.objects.filter(branch=self.request.user.barber_profile.branch)
            except Exception:
                qs = Client.objects.none()
        self.filterset = ClientFilter(self.request.GET, queryset=qs)
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['filter'] = self.filterset
        ctx['total'] = self.filterset.qs.count()
        return ctx


class ClientDetailView(LoginRequiredMixin, DetailView):
    model = Client
    template_name = 'clients/client_detail.html'
    context_object_name = 'client'

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        ctx['appointments'] = self.object.appointments.select_related(
            'barber__user', 'service'
        ).order_by('-date', '-time')[:10]
        return ctx


class ClientCreateView(LoginRequiredMixin, CreateView):
    model = Client
    form_class = ClientForm
    template_name = 'clients/client_form.html'
    success_url = reverse_lazy('client-list')

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        if self.request.user.is_owner:
            barbershop = Barbershop.objects.filter(owner=self.request.user).first()
            form.fields['branch'].queryset = Branch.objects.filter(barbershop=barbershop)
        else:
            try:
                form.fields['branch'].queryset = Branch.objects.filter(
                    id=self.request.user.barber_profile.branch_id
                )
            except Exception:
                pass
        return form

    def form_valid(self, form):
        if self.request.user.is_owner:
            form.instance.barbershop = Barbershop.objects.filter(owner=self.request.user).first()
        else:
            try:
                form.instance.barbershop = self.request.user.barber_profile.barbershop
            except Exception:
                pass
        return super().form_valid(form)


class ClientUpdateView(LoginRequiredMixin, UpdateView):
    model = Client
    form_class = ClientForm
    template_name = 'clients/client_form.html'

    def get_success_url(self):
        return reverse_lazy('client-detail', kwargs={'pk': self.object.pk})


def client_search_htmx(request):
    """HTMX partial for live client search."""
    q = request.GET.get('q', '')
    if not q or len(q) < 2:
        return HttpResponse('')
    if request.user.is_owner:
        clients = Client.objects.filter(barbershop__owner=request.user)
    else:
        try:
            clients = Client.objects.filter(branch=request.user.barber_profile.branch)
        except Exception:
            clients = Client.objects.none()

    from django.db.models import Q
    clients = clients.filter(
        Q(first_name__icontains=q) | Q(last_name__icontains=q) | Q(phone__icontains=q)
    )[:8]

    from django.template.loader import render_to_string
    html = render_to_string('partials/client_search_results.html', {'clients': clients})
    return HttpResponse(html)
