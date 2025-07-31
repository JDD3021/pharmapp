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
    
    # URL pour la page des produits périmés
    path('liste-produits-prm/', views.afficher_produits_prm, name='liste-produits-prm'),
    
    # URL pour la page des produits de stock faible
    path('liste-produits-stf/', views.afficher_produits_stf, name='liste-produits-stf'),
    
    # URL pour la page des produits périmés
    path('voir-produit/<int:ID>', views.voir_produit, name='voir_produit'),
    
    path('produit/<int:produit_id>/supprimer/', views.supprimer_produit, name='supprimer-produit'),
    
    path('produit/<int:produit_id>/modifier/', views.modifier_produit, name='modifier-produit'),

]
