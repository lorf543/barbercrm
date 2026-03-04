from django.urls import path
from . import views
urlpatterns = [
    path('', views.barber_list, name='barber_list'),
]
