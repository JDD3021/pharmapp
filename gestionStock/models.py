from django.db import models
from sympy.multipledispatch.conflict import ordering

def gestionStock(self):
        pass

class Produit(models.Model):
    codeCIP = models.CharField(max_length=20, unique=True)
    nom_produit = models.CharField(max_length=150)
    type_produit = models.CharField()
    prix_produit = models.DecimalField(max_digits=10, decimal_places=2)
    nom_laboratoire = models.CharField(max_length=150)
    date_peremption = models.DateField()

    class Meta:
        verbose_name = "Produit"
        ordering = ['nom_produit']
class Categorie(models.Model):
    nom_categorie = models.CharField(max_length=150, unique=True)

    class Meta:
        verbose_name = "Categorie"
        ordering = ['nom_categorie']
