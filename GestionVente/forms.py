# forms.py

from django import forms
from .models import Client, Assurance, CommandeClient, Produit

class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ['nom', 'prenoms', 'sexe', 'adresse', 'contact', 'assurance']
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Nom du client'
            }),
            'prenoms': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Prénoms du client'
            }),
            'sexe': forms.Select(attrs={
                'class': 'form-select'
            }),
            'adresse': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 2,
                'placeholder': 'Adresse du client'
            }),
            'contact': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Numéro de téléphone'
            }),
            'assurance': forms.Select(attrs={
                'class': 'form-select'
            })
        }
        labels = {
            'nom': 'Nom *',
            'prenoms': 'Prénoms *',
            'sexe': 'Sexe',
            'adresse': 'Adresse',
            'contact': 'Contact',
            'assurance': 'Assurance'
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Rendre certains champs obligatoires
        self.fields['nom'].required = True
        self.fields['prenoms'].required = True
        
        # Ajouter une option vide pour l'assurance
        self.fields['assurance'].empty_label = "Aucune assurance"
        
        # Personnaliser les choix d'assurance avec le pourcentage
        assurance_choices = [('', 'Aucune assurance')]
        for assurance in Assurance.objects.all():
            assurance_choices.append((
                assurance.id, 
                f"{assurance.nom_assurance} ({assurance.reduction}%)"
            ))
        self.fields['assurance'].choices = assurance_choices

    def clean_nom(self):
        nom = self.cleaned_data.get('nom')
        if nom:
            return nom.title()  # Capitaliser le nom
        return nom

    def clean_prenoms(self):
        prenoms = self.cleaned_data.get('prenoms')
        if prenoms:
            return prenoms.title()  # Capitaliser les prénoms
        return prenoms

    def clean(self):
        cleaned_data = super().clean()
        nom = cleaned_data.get('nom')
        prenoms = cleaned_data.get('prenoms')
        
        # Vérifier l'unicité du client
        if nom and prenoms:
            if Client.objects.filter(nom__iexact=nom, prenoms__iexact=prenoms).exists():
                raise forms.ValidationError(
                    "Un client avec ce nom et ces prénoms existe déjà."
                )
        
        return cleaned_data


class CommandeClientForm(forms.ModelForm):
    class Meta:
        model = CommandeClient
        fields = ['client']
        widgets = {
            'client': forms.Select(attrs={
                'class': 'form-select',
                'id': 'clientSelect'
            })
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Personnaliser l'affichage des clients dans le select
        client_choices = [('', 'Sélectionner un client...')]
        for client in Client.objects.all().order_by('nom', 'prenoms'):
            label = f"{client.nom} {client.prenoms}"
            if client.contact and client.contact != 'Inconnu':
                label += f" - {client.contact}"
            if client.assurance:
                label += f" ({client.assurance.nom_assurance})"
            client_choices.append((client.id, label))
        
        self.fields['client'].choices = client_choices
        
        
class CommandeClientForm(forms.Form):
    client = forms.ModelChoiceField(
        queryset=Client.objects.all(),
        empty_label="Sélectionner un client",
        label="Client existant",
        required=False
    )
    

class LigneCommandeForm(forms.Form):
    commande = forms.ModelChoiceField(
        queryset=CommandeClient.objects.all(),
        empty_label="Numéro de commande",
        label="Commande N°",
        required=True
    )
    produit = forms.ModelChoiceField(
        queryset=Produit.objects.all(),
        empty_label="Sélection un produit",
        label="Produit"
    )
    quantite = forms.IntegerField(
        label="Quantité",
        min_value=1,
        widget=forms.TextInput(attrs={
            'value': '1',
            'class':'form-control',
            'id':'quantite_input'
            })
    )
    
