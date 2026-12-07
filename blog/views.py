from django.shortcuts import render
 
def accueil(request):
    contexte = {"titre": "Bienvenue sur mon blog", "auteur": "Équipe pédagogique"}
    return render(request, "blog/accueil.html", contexte)

