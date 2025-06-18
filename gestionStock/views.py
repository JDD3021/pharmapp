from django.shortcuts import render, redirect
from .forms import CategorieForm, ProduitForm
from .models import Categorie, Produit


def get_categorie(request):
    if request.method == "POST":
        form = CategorieForm(request.POST)
        
        if form.is_valid():
            nom = form.cleaned_data["nom"]
            categorie = Categorie(nom_categorie = nom)
            categorie.save()
            return redirect("erreur404.html")
    else:
        form = CategorieForm()
    
    return render(request, "formulaires/formCategorie.html", {"form": form})

def get_produit(request):
    if request.method == "POST":
        form = ProduitForm(request.POST)
        
        if form.is_valid():
            codeCIP = form.cleaned_data["codeCIP"]
            nom = form.cleaned_data["nom"]
            type = form.cleaned_data["type"]
            prix = form.cleaned_data["prix"]
            nom_laboratoire = form.cleaned_data["nom_laboratoire"]
            date_peremption = form.cleaned_data["date_peremption"]
            categorie = form.cleaned_data["categorie"]
            
            p=Produit()
            if p.ajouter_produit(codeCIP, nom, type, prix, nom_laboratoire, date_peremption, categorie):
                return redirect("reussite.html")
            else:
                return redirect("erreur404.html")

    else:
        form = ProduitForm()
    
    return render(request, "formulaires/formProduit.html", {"form": form})
    