from datetime import date
from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render, redirect
from .forms import UtilisateurForm
from .models import Utilisateur
from gestionStock.models import Produit, Categorie
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.contrib.auth.hashers import make_password
from django.views.decorators.csrf import csrf_exempt

# /: Page d'accueil
@csrf_exempt
def accueil(request):
    return render(request, 'accueil.html')

# erreur404/: Page d'erreur
def erreur(request):
    return render(request, 'erreur404.html')


# inscription/: URL pour s'inscrire
@csrf_exempt
def inscription(request):
    if request.method == 'POST':
        form = UtilisateurForm(request.POST)
        if form.is_valid():
            nom = form.cleaned_data["nom_utilisateur"]
            prenom = form.cleaned_data["prenom_utilisateur"]
            email = form.cleaned_data["email_utilisateur"]
            mot_de_passe = form.cleaned_data["mot_de_passe_utilisateur"]
            adresse = form.cleaned_data["adresse_utilisateur"]
            date_de_naissance = form.cleaned_data["date_de_naissance"]
            telephone = form.cleaned_data["telephone_utilisateur"]
            is_active = form.cleaned_data["is_active"]
            is_admin = form.cleaned_data["is_admin"]

            # Instance utilisateur
            user = Utilisateur(nom_utilisateur = nom, prenom_utilisateur = prenom, email_utilisateur = email, mot_de_passe_utilisateur = make_password(mot_de_passe), date_de_naissance = date_de_naissance, adresse_utilisateur = adresse, telephone_utilisateur = telephone, is_active = is_active, is_admin = is_admin)
            user.save()

            return redirect('docteur')
        
    else:
        form = UtilisateurForm()
    return render(request, 'inscription/inscription.html', {'form': form})



# index/: URL - Méthode test / Page d'essais; 
@csrf_exempt
def index(request):
    return render(request, 'test.html')

# docteur/: URL de l'espace de travail du docteur
@csrf_exempt
def docteur(request):
    date_aujourdhui = date.today()
    produits = Produit.objects.all()
    return render(request, 'utilisateurs/docteur/index.html', {
        'produits':produits,
        'date_aujourdhui': date_aujourdhui
    })

# assistant/: URL de l'espace de travail du docteur assistant
@csrf_exempt
def assistant(request):
    return render(request, 'utilisateurs/assistant/index.html')

# caissier/: URL de l'espace de travail du docteur caissier
@csrf_exempt
def caissier(request):
    return render(request, 'utilisateurs/caissier/index.html')

# vendeur/: URL de l'espace de travail du docteur vendeur
@csrf_exempt
def vendeur(request):
    return render(request, 'utilisateurs/vendeur/index.html')

# comptable/: URL de l'espace de travail du docteur comptable
@csrf_exempt
def comptable(request):
    return render(request, 'utilisateurs/comptable/index.html')