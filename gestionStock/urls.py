from django.urls import path
from authentification import views
from . import views

urlpatterns = [
    # URL pour le formulaire d'une nouvelle categorie
    path('form-categorie', views.get_categorie, name='form-categorie'),

    # URL pour le formulaire d'un nouveau produit
    path('form-produit', views.get_produit, name='form-produit'),
    
    # URL pour la page d'erreur
    path('erreur404', views.erreur404, name='erreur404'),

    # URL pour la page de réussite
    path('reussite', views.reussite, name='reussite'),
    
    # URL pour la page d'inventaire
    path('liste-produits/', views.afficher_produits, name='liste-produits'),
    
]
