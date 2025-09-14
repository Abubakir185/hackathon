from django.urls import path
from .views import register_view, login_view, home_view, appointment_view, admin_view

urlpatterns = [
    path('', home_view, name='home'),
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('booking/', appointment_view, name="booking"),
    path('doctor/', admin_view, name="doctor"),
]

