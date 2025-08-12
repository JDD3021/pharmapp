from django.shortcuts import render

def NouvelleVente(request):
    return render(request, "nouvelle_vente.html")


def HistoriqueVentes(request):
    return render(request, "historique_vente.html")
