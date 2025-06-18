from django.urls import path
from authentification import views
from . import views


urlpatterns = [
    # URL pour le formulaire d'une nouvelle categorie
    path('form-categorie', views.get_categorie, name='form-categorie'),

    # URL pour le formulaire d'un nouveau produit
    path('form-produit', views.get_produit, name='form-produit'),

]