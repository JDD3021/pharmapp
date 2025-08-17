# À ajouter dans votre fichier urls.py

from django.urls import path
from . import views

urlpatterns = [
    # ... vos autres URLs existantes ...
    
    # URLs pour les ventes
    path('nouvelle-vente/', views.NouvelleVente, name='nouvelle-vente'),
    path('encaisser-vente/', views.EncaisserVente, name='encaisser-vente'),
    path('historique-vente/', views.HistoriqueVentes, name='historique-vente'),
    path('facture/<int:facture_id>/', views.FactureDetail, name='facture-detail'),
    path('supprimer-commande/<int:commande_id>/', views.supprimer_commande, name='supprimer-commande'),
    
    # URLs pour les clients
    path('nouveau-client/', views.get_client, name='nouveau-client'),
    path('ajout-client-ajax/', views.ajout_client_ajax, name='ajout-client-ajax'),
    
    
   

]