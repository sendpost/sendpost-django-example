"""Email app URL configuration."""
from django.urls import path
from .views import SendEmailView

urlpatterns = [
    path('send-email/', SendEmailView.as_view(), name='send-email'),
]
