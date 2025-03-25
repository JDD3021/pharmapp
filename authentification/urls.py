from django.contrib import admin
from django.urls import path
from authentification import views
from django.contrib.auth.views import LoginView, LogoutView


urlpatterns = [
    # URL pour l'inscription
    path('inscription/', views.inscription, name='inscription'),

    # URL pour la page de test
    path('index/', views.index, name='index'),

    # path('register/', views.register, name='register'),

]