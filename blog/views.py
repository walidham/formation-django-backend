from django.shortcuts import render
 
def accueil(request):
    contexte = {"titre": "Bienvenue sur mon blog", "auteur": "Équipe pédagogique"}
    return render(request, "blog/accueil.html", contexte)

def a_propos(request):
    contexte = {"titre": "À propos de ce blog"}
    return render(request, "blog/a_propos.html", contexte)