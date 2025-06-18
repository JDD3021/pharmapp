from django import forms
from .models import Categorie

class CategorieForm(forms.Form):
    nom = forms.CharField()
    
    
class ProduitForm(forms.Form):
    codeCIP = forms.CharField()
    nom = forms.CharField()
    type = forms.ChoiceField()
    prix = forms.DecimalField(
        min_value=0.0,
        max_digits=10,
        decimal_places=2,
        widget=forms.NumberInput(attrs={'step':'0.1'})
    )
    nom_laboratoire = forms.CharField()
    date_peremption = forms.DateField(
        widget=forms.DateInput(attrs={
            'type':'date'
        })
    )
    categorie = forms.ModelChoiceField(queryset=Categorie.objects.all())
    
    
