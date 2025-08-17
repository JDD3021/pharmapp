from django.shortcuts import render, redirect, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from .models import Client, CommandeClient, LigneCommande, Facture, Assurance
from gestionStock.models import Produit
from .forms import ClientForm, CommandeClientForm
import json
from decimal import Decimal
from django.urls.base import reverse
from django.http.response import HttpResponse
from django.db.models import Q
from datetime import date
from django.db.models import Sum
from django.utils.timezone import now




def NouvelleVente(request):
    clients = Client.objects.all().order_by('nom', 'prenoms')
    produits = Produit.objects.filter(stock_initial__gt=0).order_by('nom_produit')
    assurances = Assurance.objects.all().order_by('nom_assurance')
    
    cmd = CommandeClient.objects.create()
    
    facture = Facture.objects.create(
        commande=cmd,
        montant_total=0
    )

    return render(request, "nouvelle_vente.html", {
        "clients": clients,
        "produits": produits,
        "assurances": assurances,
        "commande": cmd,
        "facture": facture
    })


def EncaisserVente(request):
    if request.method == "POST":
        client_id = request.POST.get("client")
        produits_raw = request.POST.getlist("produits[]")  

        import json
        produits = [json.loads(p) for p in produits_raw]

        client = get_object_or_404(Client, id=client_id)
        
        cmd_id = request.POST.get("commande_id")
        commande = get_object_or_404(CommandeClient, id=int(cmd_id))
        
        facture_id = request.POST.get("facture_id")
        facture = get_object_or_404(Facture, id=int(facture_id))
        
        commande.client = client
        commande.save()
        
        facture.commande = commande
        facture.montant_total = commande.total_avec_reduction()
        facture.save()


        total = 0
        for produit in produits:
            produit_id = produit["id"]
            quantite = int(produit["quantite"])
            produit_obj = get_object_or_404(Produit, id=produit_id)

            LigneCommande.objects.create(
                commande=commande,
                produit=produit_obj,
                quantite=quantite
            )

            total += produit_obj.prix_vente * quantite
            
             # Déduire du stock
            produit_obj.stock_initial -= quantite
            produit_obj.save()

        facture.montant_total = total
        facture.save()

        return render(request, "br_encaisser_vente.html", {
            "commande": commande,
            "facture": facture
        })

    return render(request, "erreur404.html")


def HistoriqueVentes(request):
    # Date du jour
    date_aujourdhui = date.today()
    
    today = now().date()

    # Ventes aujourd'hui
    ventes_aujourdhui = Facture.objects.filter(date__year=today.year, date__month=today.month, date__day = today.day)
    nb_ventes_aujourdhui = ventes_aujourdhui.count()
    ca_aujourdhui = ventes_aujourdhui.aggregate(total=Sum('montant_total'))['total'] or 0

    # Mois courant

    ventes_mois = Facture.objects.filter(date__year=today.year, date__month=today.month)
    nb_ventes_mois = ventes_mois.count()
    ca_mois = ventes_mois.aggregate(total=Sum('montant_total'))['total'] or 0

    # Historique général
    commandes = CommandeClient.objects.all()
    factures = Facture.objects.select_related('commande__client').all().order_by('-date')

    return render(request, "historique_vente.html", {
        'factures': factures,
        'commandes': commandes,
        'vente_aujourdhui': nb_ventes_aujourdhui,
        'ca_aujourdhui': ca_aujourdhui,
        'vente_mois': nb_ventes_mois,
        'ca_mois': ca_mois,
    })


def FactureDetail(request, facture_id):

    facture = get_object_or_404(Facture, id = facture_id)
    
    return render(request, "facture_detail.html", {'facture': facture})


@csrf_exempt
def supprimer_commande(request, commande_id):
    
    commande = get_object_or_404(CommandeClient, id=commande_id)
    if commande:
        commande.delete()
        return redirect("historique-vente")
    return render(request, "erreur404.html")


def get_client(request):
    if request.method == "POST":
        form = ClientForm(request.POST)
        
        if form.is_valid():
            # Récupération des données du formulaire
            nom = form.cleaned_data["nom"]
            prenoms = form.cleaned_data["prenoms"]
            sexe = form.cleaned_data["sexe"]
            adresse = form.cleaned_data["adresse"]
            contact = form.cleaned_data.get("contact", "Inconnu")
            assurance = form.cleaned_data["assurance"]
            
            # Création du client
            client = Client.objects.create(
                nom=nom,
                prenoms=prenoms,
                sexe=sexe,
                adresse=adresse,
                contact=contact,
                assurance=assurance
            )
            
            # Si c'est une requête AJAX, retourner JSON
            if request.headers.get('Content-Type') == 'application/json':
                return JsonResponse({
                    'success': True,
                    'client': {
                        'id': client.id,
                        'nom': client.nom,
                        'prenoms': client.prenoms,
                        'contact': client.contact,
                        'adresse': client.adresse,
                        'assurance': client.assurance.nom_assurance if client.assurance else 'Aucune',
                        'reduction': float(client.assurance.reduction) if client.assurance else 0
                    }
                })
            
            return redirect('nouvelle-vente')
    else:
        form = ClientForm()
    
    return render(request, "new_client.html", {"form_client": form})


@csrf_exempt
def ajout_client_ajax(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)
            
            nom = data.get('nom', '').strip()
            prenoms = data.get('prenoms', '').strip()
            sexe = data.get('sexe', 'non mentionné')
            adresse = data.get('adresse', 'Non précisée')
            contact = data.get('contact', 'Inconnu')
            assurance_id = data.get('assurance_id')
            
            # Validation des champs obligatoires
            if not nom or not prenoms:
                return JsonResponse({
                    'success': False,
                    'error': 'Le nom et le prénom sont obligatoires'
                })
            
            # Vérifier si le client existe déjà
            if Client.objects.filter(nom__iexact=nom, prenoms__iexact=prenoms).exists():
                return JsonResponse({
                    'success': False,
                    'error': 'Un client avec ce nom et prénom existe déjà'
                })
            
            # Récupération de l'assurance si spécifiée
            assurance = None
            if assurance_id:
                try:
                    assurance = Assurance.objects.get(id=assurance_id)
                except Assurance.DoesNotExist:
                    pass
            
            # Création du client
            client = Client.objects.create(
                nom=nom.title(),  # Capitaliser le nom
                prenoms=prenoms.title(),  # Capitaliser le prénom
                sexe=sexe,
                adresse=adresse,
                contact=contact,
                assurance=assurance
            )
            
            return JsonResponse({
                'success': True,
                'client': {
                    'id': client.id,
                    'nom': client.nom,
                    'prenoms': client.prenoms,
                    'contact': client.contact,
                    'adresse': client.adresse,
                    'assurance': client.assurance.nom_assurance if client.assurance else 'Aucune',
                    'reduction': float(client.assurance.reduction) if client.assurance else 0
                },
                'message': 'Client ajouté avec succès'
            })
            
        except json.JSONDecodeError:
            return JsonResponse({
                'success': False,
                'error': 'Données JSON invalides'
            })
        except Exception as e:
            return JsonResponse({
                'success': False,
                'error': f'Erreur lors de la création du client: {str(e)}'
            })
    
    return JsonResponse({'success': False, 'error': 'Méthode non autorisée'})




