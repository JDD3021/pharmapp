from django.db import models

# Create your models here.
class utilisateurn(models.Model):
    id_utilisateur = models.AutoField(primary_key=True)
    nom_utilisateur = models.CharField(max_length=100)
    prenom_utilisateur = models.CharField(max_length=100)
    email_utilisateur = models.EmailField(max_length=100)
    mot_de_passe_utilisateur = models.CharField(max_length=100)
    class Meta:
        db_table = "utilisateurs"
        