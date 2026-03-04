from django.urls import path
from . import views
urlpatterns = [
    path('', views.broadcast_list, name='broadcast_list'),
]
