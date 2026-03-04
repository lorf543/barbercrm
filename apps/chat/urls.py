from django.urls import path
from . import views

urlpatterns = [
    path('<int:barbershop_id>/', views.chat_widget, name='chat-widget'),
    path('<int:barbershop_id>/action/', views.chat_action, name='chat-action'),
]
