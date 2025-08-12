from django.urls import path
from . import views

urlpatterns = [
        path('nouvelle-vente', views.NouvelleVente, name='nouvelle-vente'),
        path('historique-vente', views.HistoriqueVentes, name='historique-vente'),
]
