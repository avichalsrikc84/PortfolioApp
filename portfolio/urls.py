from django.urls import path
from . import views

urlpatterns = [
    path('', views.welcome_view, name='welcome'),  
    path('home/', views.home, name='home'),
    path('contact/', views.contact_view, name='contact'),
    path('owner/', views.owner_dashboard, name='owner_dashboard'),
    path("owner/login/", views.owner_login, name="owner_login"),
    path("owner/", views.owner_dashboard, name="owner_dashboard"),
]