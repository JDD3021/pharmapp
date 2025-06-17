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




class Approvisionnement(models.Model):
    id_approvisionnement = models.AutoField(primary_key=True)
    date_approvisionnement = models.DateField(auto_now_add=True)
    fournisseur = models.CharField(max_length=150)
    statut_approvisionnement = models.CharField(max_length=50, choices=[('En attente', 'En attente'), ('Terminé', 'Terminé')])

    class Meta:
        verbose_name = "Approvisionnement"
        ordering = ['date_approvisionnement']

