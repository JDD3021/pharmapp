from datetime import date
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
        return f"{self.nom_categorie}"
    


class Produit(models.Model):
    TYPE_CHOICES = [
        ("injectable", "Injectable"),
        ("buvable", "Buvable"),
        ("topique", "Topique (crème, pommade)"),
        ("ophtalmique", "Ophtalmique"),
        ("otique", "Otiques"),
        ("inhalable", "Inhalable"),
        ("vitamine", "Vitamine / Complément"),
        ("cosmetique", "Cosmétique / Hygiène"),
        ("materiel", "Matériel médical"),
    ]

    codeCIP = models.CharField(max_length=20, unique=True)
    nom_produit = models.CharField(max_length=150)
    type_produit = models.CharField(max_length=50, choices=TYPE_CHOICES)
    nom_laboratoire = models.CharField(max_length=150, blank=True)
    date_peremption = models.DateField()

    prix_achat = models.DecimalField(max_digits=10, decimal_places=2)
    prix_vente = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

    stock_initial = models.PositiveIntegerField(default=1)
    stock_minimum = models.PositiveIntegerField(default=1)
    emplacement = models.CharField(max_length=100, blank=True)

    # Relation Produit -> Categorie (ManyToOne)
    categorie = models.ForeignKey(Categorie, on_delete=models.CASCADE)

    class Meta:
        verbose_name = "Produit"
        ordering = ['id']

    def __str__(self):
        return f"{self.nom_produit} ({self.codeCIP})"

    def est_en_alerte(self):
        return self.stock_initial <= self.stock_minimum

    def est_perime(self):
        return self.date_peremption < date.today()
