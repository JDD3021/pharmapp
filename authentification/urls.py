from django.contrib import admin
from django.urls import path
from authentification import views
from django.contrib.auth.views import LoginView, LogoutView


urlpatterns = [
    # URL pour l'inscription
    path('inscription/', views.inscription, name='inscription'),

    # URL pour la page d'accueil
    path('', views.accueil, name='accueil'),

    # URL pour l'espace de travail du docteur
    path('docteur/', views.docteur, name='docteur'),

    # URL pour l'espace de travail du docteur assistant
    path('assistant/', views.assistant, name='assistant'),

    # URL pour l'espace de travail du docteur caissier
    path('caissier/', views.caissier, name='caissier'),

    # URL pour l'espace de travail du docteur vendeur
    path('vendeur/', views.vendeur, name='vendeur'),

    # URL pour l'espace de travail du docteur comptable
    path('comptable/', views.comptable, name='comptable'),

]