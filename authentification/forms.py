from django import forms

class UtilisateurForm(forms.Form):
    nom_utilisateur = forms.CharField(max_length=150, label="Nom d'utilisateur")
    prenom_utilisateur = forms.CharField(max_length=150, label="Prénom")
    email_utilisateur = forms.EmailField(max_length=150, label="Email")
    mot_de_passe_utilisateur = forms.CharField(
        max_length=150, 
        widget=forms.PasswordInput, 
        label="Mot de passe"
    )
    date_de_naissance = forms.DateField(label="Date de naissance", widget=forms.DateInput(attrs={'type': 'date'}))
    adresse_utilisateur = forms.CharField(max_length=150, label="Adresse")
    telephone_utilisateur = forms.CharField(max_length=150, label="Téléphone")
    is_active = forms.BooleanField(initial=True, required=False, label="Actif")
    is_admin = forms.BooleanField(initial=False, required=False, label="Administrateur")