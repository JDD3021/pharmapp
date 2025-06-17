from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import render, redirect
from .forms import UtilisateurForm
from .models import Utilisateur
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from aiohttp.client import request


# /: Page d'accueil
def accueil(request):
    return render(request, 'index.html')

# inscription/: URL pour s'inscrire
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
            user = Utilisateur(nom_utilisateur = nom, prenom_utilisateur = prenom, email_utilisateur = email, mot_de_passe_utilisateur = mot_de_passe, date_de_naissance = date_de_naissance, adresse_utilisateur = adresse, telephone_utilisateur = telephone, is_active = is_active, is_admin = is_admin)
            user.save()

            return redirect('index')
        
    else:
        form = UtilisateurForm()
    return render(request, 'inscription/inscription.html', {'form': form})

# def inscription(request):
#     if request.method == 'POST':
#         form = UserCreationForm(request.POST)
#         if form.is_valid():
#             user = form.save()
#             login(request, user)
#             return redirect('index')
#     else:
#         form = UtilisateurForm()
#     return render(request, 'inscription/inscription.html', {'form': form})



# index/: URL - Méthode test / Page d'essais; 
def index(request):
    return render(request, 'test.html')

# docteur/: URL de l'espace de travail du docteur
def docteur(request):
    return render(request, 'utilisateurs/docteur/index.html')

# assistant/: URL de l'espace de travail du docteur assistant
def assistant(request):
    return render(request, 'utilisateurs/assistant/index.html')

# caissier/: URL de l'espace de travail du docteur caissier
def caissier(request):
    return render(request, 'utilisateurs/caissier/index.html')

# vendeur/: URL de l'espace de travail du docteur vendeur
def vendeur(request):
    return render(request, 'utilisateurs/vendeur/index.html')

# comptable/: URL de l'espace de travail du docteur comptable
def comptable(request):
    return render(request, 'utilisateurs/comptable/index.html')