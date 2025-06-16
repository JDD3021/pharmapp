from django.db import models


class Utilisateur(models.Model): 

    nom_utilisateur = models.CharField(max_length=150)
    prenom_utilisateur = models.CharField(max_length=150)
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

    def gestionProduit(self):
        pass

    def gestionInventaire(self):
        pass

    def gestionCommande(self):
        pass

    def gestionStock(self):
        pass

    def gestionVente(self):
        pass

    def gestionClient(self):
        pass

    def gestionEncaissement(self):
        pass

    def gestionComptable(self):
        pass

    def afficherHistoriqueVente(self):
        pass

    def etablirStockBase(self):
        pass


class Profil(models.Model): 

    user = models.OneToOneField(Utilisateur, on_delete=models.CASCADE)
    bio = models.TextField(blank=True)

    class Meta:
        verbose_name = "Profil"
        ordering = ['user']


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

