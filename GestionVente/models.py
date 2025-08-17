from django.db import models
from gestionStock.models import Produit
from django.utils import timezone
from decimal import Decimal


class Assurance(models.Model):
    nom_assurance = models.CharField(max_length=100)
    reduction = models.DecimalField(max_digits=5, decimal_places=2) 
    
    def __str__(self):
        return self.nom_assurance


class Client(models.Model):
    SEXES = [
        ('féminin', 'Féminin'),
        ('masculin', 'Masculin'),
        ('non mentionné', 'Non mentionné')
    ]
    
    nom = models.CharField(max_length=127)
    prenoms = models.CharField(max_length=255)
    sexe = models.CharField(choices=SEXES, max_length=20, default='non mentionné')
    adresse = models.CharField(max_length=255, default="Non précisée")
    contact = models.CharField(max_length=15, default="Inconnu")
    assurance = models.ForeignKey(Assurance, on_delete=models.SET_NULL, null=True, blank=True)
    
    def __str__(self):
        return f"{self.nom} {self.prenoms}"


class CommandeClient(models.Model):
    client = models.ForeignKey(Client, on_delete=models.SET_NULL, null=True, blank=True)
    date_cmd = models.DateTimeField(default=timezone.now)
    
    def total_commande(self):
        """Calcule le total de la commande avant réduction"""
        total = Decimal('0.00')
        for ligne in self.lignecommande_set.all():
            total += ligne.prix_total()
        return total
    
    def total_avec_reduction(self):
        """Calcule le total avec réduction d'assurance"""
        total = self.total_commande()
        if self.client and self.client.assurance:
            reduction = self.client.assurance.reduction
            total = total * (Decimal('100') - reduction) / Decimal('100')
        return total
    
    def montant_reduction(self):
        """Calcule le montant de la réduction"""
        if self.client and self.client.assurance:
            return self.total_commande() * self.client.assurance.reduction / Decimal('100')
        return Decimal('0.00')
    
    def __str__(self):
        return f"Commande #{self.id} - {self.client}"


class LigneCommande(models.Model):
    commande = models.ForeignKey(CommandeClient, on_delete=models.CASCADE)
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    quantite = models.PositiveIntegerField()
    
    def prix_total(self):
        return Decimal(str(self.produit.prix_vente)) * Decimal(str(self.quantite))
    
    def __str__(self):
        return f"{self.produit.nom_produit} x {self.quantite}"
    

class Facture(models.Model):
    MOYENS_PAIEMENT = [
        ('especes', 'Espèces'),
        ('carte_bancaire', 'Carte bancaire'),
        ('mobile_money', 'Mobile Money'),
        ('cheque', 'Chèque'),
        ('virement', 'Virement bancaire'),
    ]
    
    commande = models.OneToOneField(CommandeClient, on_delete=models.CASCADE)
    moyen_paiement = models.CharField(max_length=50, choices=MOYENS_PAIEMENT)
    date = models.DateTimeField(default=timezone.now)
    montant_total = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        client = self.commande.client if self.commande and self.commande.client else "Inconnu"
        return f"Facture #{self.id} - {client}"