from datetime import date
from django.shortcuts import get_object_or_404, render, redirect
from .forms import CategorieForm, ProduitForm
from .models import Categorie, Produit
from django.views.decorators.csrf import csrf_exempt
from aiohttp.client import request
from django.contrib import messages


def erreur404(request):
    return render(request, "erreur404.html")


def reussite(request):
    return render(request, "reussite.html")


def get_categorie(request):
    if request.method == "POST":
        form = CategorieForm(request.POST)
        
        if form.is_valid():
            nom = form.cleaned_data["nom"]
            categorie = Categorie(nom_categorie=nom)
            categorie.save()
            return redirect("docteur")
    else:
        form = CategorieForm()
    
    return render(request, "formulaires/formCategorie.html", {"form": form})


from django.shortcuts import render, redirect
from .forms import ProduitForm
from .models import Produit

def get_produit(request):
    if request.method == "POST":
        form = ProduitForm(request.POST)

        if form.is_valid():
            # Récupération des données du formulaire
            codeCIP = form.cleaned_data["codeCIP"]
            nom_produit = form.cleaned_data["nom_produit"]
            type_produit = form.cleaned_data["type_produit"]
            prix_achat = form.cleaned_data["prix_achat"]
            prix_vente = form.cleaned_data.get("prix_vente")
            nom_laboratoire = form.cleaned_data.get("nom_laboratoire", "")
            date_peremption = form.cleaned_data["date_peremption"]
            stock_initial = form.cleaned_data["stock_initial"]
            stock_minimum = form.cleaned_data["stock_minimum"]
            emplacement = form.cleaned_data.get("emplacement", "")
            categorie = form.cleaned_data["categorie"]

            # Création du produit
            Produit.objects.create(
                codeCIP=codeCIP,
                nom_produit=nom_produit,
                type_produit=type_produit,
                prix_achat=prix_achat,
                prix_vente=prix_vente,
                nom_laboratoire=nom_laboratoire,
                date_peremption=date_peremption,
                stock_initial=stock_initial,
                stock_minimum=stock_minimum,
                emplacement=emplacement,
                categorie=categorie
            )

            return redirect('docteur')  # Redirige vers la bonne page après succès

    else:
        form = ProduitForm()

    return render(request, "formulaires/formProduit.html", {"form": form})



def accueil_stock(request):
    date_aujourdhui = date.today()
    produits = Produit.objects.all()
    
    return render(request, "index.html", {
        "produits":produits,
        "date_aujourdhui":date_aujourdhui
    })
    

def afficher_produits(request):
    date_aujourdhui = date.today()
    produits = Produit.objects.all()
    
    return render(request, "inventaire/ListeProduits.html", {
        "produits":produits,
        "date_aujourdhui":date_aujourdhui
    })
    
def afficher_produits_prm(request):
    date_aujourdhui = date.today()
    produits = Produit.objects.filter(date_peremption__lt=date_aujourdhui)
        
    return render(request, "inventaire/ProduitsPerimes.html", {
        "produits":produits,
        "date_aujourdhui":date_aujourdhui
    })
    
def afficher_produits_stf(request):
    date_aujourdhui = date.today()
    produits = Produit.objects.all()
        
    return render(request, "inventaire/ListeStockFaible.html", {
        "produits":produits,
        "date_aujourdhui":date_aujourdhui
    })
    
def voir_produit(request, ID):
    date_aujourdhui = date.today()
    produit = Produit.objects.filter(id=ID)
    
    return render(request, "inventaire/VoirProduit.html", {
        "produit":produit,
        "date_aujourdhui":date_aujourdhui
    })
    
def supprimer_produit(request, produit_id):
    produit = get_object_or_404(Produit, id=produit_id)
    produit.delete()
    messages.success(request, f"Le produit « {produit.nom_produit} » a bien été supprimé.")
    return redirect('liste-produits')  

def modifier_produit(request, produit_id):
    date_aujourdhui = date.today()
    produit = Produit.objects.filter(id=produit_id)
    
    return render(request, "inventaire/VoirProduit.html", {
        "produit":produit,
        "date_aujourdhui":date_aujourdhui
    })