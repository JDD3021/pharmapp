from django.db import models
from sympy.multipledispatch.conflict import ordering

def gestionStock(self):
        pass

class Categorie(models.Model):
    nom_categorie = models.CharField(max_length=150, unique=True)

    class Meta:
        verbose_name = "Categorie"
        ordering = ['nom_categorie']

    def __str__(self):
        return f"nom: {self.nom_categorie}, type: {self.type_ }" 
    
    
class Produit(models.Model):
    codeCIP = models.CharField(max_length=20, unique=True)
    nom_produit = models.CharField(max_length=150)
    type_produit = models.CharField()
    prix_produit = models.DecimalField(max_digits=10, decimal_places=2)
    nom_laboratoire = models.CharField(max_length=150)
    date_peremption = models.DateField()
    # Relation many-to-one entre Produit et Categorie
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE)

    class Meta:
        verbose_name = "Produit"
        ordering = ['nom_produit']
        
    def ajouter_produit(self, codeCIP, nom, type, prix, nom_lab, date, categorie):
        produit = self.objects.create(codeCIP = codeCIP, nom_produit = nom, type_produit = type, prix_produit = prix, nom_laboratoire = nom_lab, date_peremption = date, categorie = categorie)
        produit.save()
        return produit
        
    
    def __str__(self):
        return f"nom: {self.nom_categorie}, type: {self.type_produit}"     
    


