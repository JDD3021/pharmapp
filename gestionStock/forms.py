from django import forms
from .models import Categorie, Produit


class CategorieForm(forms.Form):
    nom = forms.CharField(label="Nom de la carégorie")
    

class ProduitForm(forms.Form):
    TYPE_CHOICES = Produit.TYPE_CHOICES

    codeCIP = forms.CharField(
        max_length=20,
        label="Code CIP",
        widget=forms.TextInput(attrs={'placeholder': '123456789012'})
    )

    nom_produit = forms.CharField(
        max_length=150,
        label="Nom du produit",
        widget=forms.TextInput(attrs={'placeholder': 'Ex: Doliprane 1000mg'})
    )

    type_produit = forms.ChoiceField(
        choices=TYPE_CHOICES,
        label="Forme pharmaceutique"
    )

    nom_laboratoire = forms.CharField(
        max_length=150,
        required=False,
        label="Laboratoire",
        widget=forms.TextInput(attrs={'placeholder': 'Ex: Sanofi'})
    )

    date_peremption = forms.DateField(
        label="Date de péremption",
        widget=forms.DateInput(attrs={'type': 'date'})
    )

    prix_achat = forms.DecimalField(
        max_digits=10,
        decimal_places=2,
        label="Prix d’achat (CFA)"
    )

    prix_vente = forms.DecimalField(
        max_digits=10,
        decimal_places=2,
        label="Prix de vente (CFA)",
        required=False
    )

    stock_initial = forms.IntegerField(
        min_value=0,
        label="Stock initial"
    )

    stock_minimum = forms.IntegerField(
        min_value=0,
        label="Stock minimum"
    )

    emplacement = forms.CharField(
        max_length=100,
        required=False,
        label="Emplacement",
        widget=forms.TextInput(attrs={'placeholder': 'Ex: Étagère A-12'})
    )

    categorie = forms.ModelChoiceField(
        queryset=Categorie.objects.all(),
        label="Catégorie",
        empty_label="Sélectionner une catégorie"
    )
