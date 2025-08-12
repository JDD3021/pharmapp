from django.db import models
from gestionStock.models import Produit
from django.utils import timezone


class Assurance(models.Model):
    nom_assurance = models.CharField(max_length=100)
    reduction = models.DecimalField(max_digits=5, decimal_places=2) 
    
    def __str__(self):
        return self.nom_assurance

class Client(models.Model):
    nom_client = models.CharField(max_length=127)
    prenom = models.CharField(max_length=255)
    adresse = models.CharField(max_length=255, default="Non précisée")
    contact = models.CharField(max_length=15, default="Inconnu")
    assurance = models.ForeignKey(Assurance, on_delete=models.SET_NULL, null=True, blank=True)
    
    def __str__(self):
        return f"{self.nom_client} {self.prenom}"


class CommandeClient(models.Model):
    client = models.ForeignKey(Client, on_delete=models.SET_NULL, null=True, blank=True)
    date_cmd = models.DateTimeField(default=timezone.datetime.now)
    
    def total_commande(self):
        for ligne in self.lignecommande_set.all():
            total =+ ligne.prix_total()
        return total
            
    
    def __str__(self):
        return f"Commande #{self.id} - {self.client}"

class LigneCommande(models.Model):
    commande = models.ForeignKey(CommandeClient, on_delete=models.CASCADE)
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    quantite = models.PositiveIntegerField()
    date_cmd = models.DateField(default=timezone.now)
    heure_cmd = models.TimeField(default=timezone.now)
    
    def prix_total(self):
        return self.produit.prix_vente * self.quantite
    
    def __str__(self):
        return f"{self.produit.nom_produit} x {self.quantite}"
    

class Facture(models.Model):
    commande = models.OneToOneField(CommandeClient, on_delete=models.CASCADE)
    moyen_paiement = models.CharField(max_length=50, choices=[])
    date = models.DateField(default=timezone.now)
    montant_total = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        client = self.commande.client if self.commande and self.commande.client else "Inconnu"
        return f"Facture #{self.id} - {client}"
    
    
