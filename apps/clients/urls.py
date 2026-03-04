from django.urls import path
from . import views

urlpatterns = [
    path('', views.ClientListView.as_view(), name='client-list'),
    path('new/', views.ClientCreateView.as_view(), name='client-create'),
    path('<int:pk>/', views.ClientDetailView.as_view(), name='client-detail'),
    path('<int:pk>/edit/', views.ClientUpdateView.as_view(), name='client-edit'),
    path('search/', views.client_search_htmx, name='client-search'),
]
