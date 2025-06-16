from django.db import models


class Utilisateur(models.Model): 

    nom_utilisateur= models.CharField(max_length=150)
    prenom_utilisateur= models.CharField(max_length=150)
    email_utilisateur = models.EmailField(max_length=150)
    mot_de_passe_utilisateur = models.CharField(max_length=150)
    date_de_naissance = models.DateField()
    adresse_utilisateur = models.CharField(max_length=150)
    telephone_utilisateur = models.CharField(max_length=150)
    date_inscription = models.DateField(auto_now_add=True)
    is_active = models.BooleanField(default = True)
    is_admin = models.BooleanField(default = True)


    class Meta:
        verbose_name = "User"
        ordering = ['nom_utilisateur']
        unique_together = ['email_utilisateur', 'nom_utilisateur']

    def gestionProduit():
        pass

    def gestionInventaire():
        pass

    def gestionCommande():
        pass

    def gestionStock():
        pass

    def gestionVente():
        pass

    def gestionClient():
        pass

    def gestionEncaissement():
        pass

    def gestionComptable():
        pass

    def afficherHistoriqueVente():
        pass

    def etablirStockBase():
        pass

class Profil(models.Model): 

    user = models.OneToOneField(Utilisateur, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)

    class Meta:
        verbose_name = "Profil"
        ordering = ['user']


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

class Approvisionnement(models.Model):
    id_approvisionnement = models.AutoField(primary_key=True)
    date_approvisionnement = models.DateField(auto_now_add=True)
    fournisseur = models.CharField(max_length=150)
    statut_approvisionnement = models.CharField(max_length=50, choices=[('En attente', 'En attente'), ('Terminé', 'Terminé')])

    class Meta:
        verbose_name = "Approvisionnement"
        ordering = ['date_approvisionnement']


class LigneApprovisionnement(models.Model):
    date_approvisionnement = models.ForeignKey(Approvisionnement, on_delete=models.CASCADE, related_name='lignes')
    quantite_produit = models.PositiveIntegerField()
    

    class Meta:
        verbose_name = "Ligne Approvisionnement"
        ordering = ['approvisionnement']


class Inventaire(models.Model):
    id_inventaire = models.AutoField(primary_key=True)
    date_inventaire = models.DateField(auto_now_add=True)
    quantite = models.PositiveIntegerField()

    class Meta:
        verbose_name = "Inventaire"
        ordering = ['date_inventaire']

    def __str__(self):
        return f"Inventaire {self.id_inventaire} - {self.date_inventaire}"
    
    def initialiser_fiche(self):
        # Logique pour initialiser la fiche d'inventaire
        pass

    def comparaison_inventaire(self):
        # Logique pour comparer l'inventaire
        pass

class Ligne_commande(models.Model):
    id_ligne_commande = models.AutoField(primary_key=True)
    produit = models.ForeignKey(Produit, on_delete=models.CASCADE)
    quantite = models.PositiveIntegerField()
    date = models.DateTimeField(auto_now_add=True)
    prix_unitaire = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        verbose_name = "Ligne Commande"
        ordering = ['id_ligne_commande']








# class Vendeur(Utilisateur):
#     pass

# class Comptable(Utilisateur):
#     pass

# class Caissier(Vendeur):
#     pass

# class PharmacienAssistant (Vendeur):
#     pass

# class Pharmacien(Comptable, PharmacienAssistant):
#     pass

