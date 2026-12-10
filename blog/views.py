from django.shortcuts import render, get_object_or_404, Http404
from django.views.generic import ListView, DetailView, TemplateView
from django.http import JsonResponse
from .models import Article, Categorie
 
def accueil(request):
    contexte = {"titre": "Bienvenue sur mon blog", "auteur": "Équipe pédagogique"}
    return render(request, "blog/accueil.html", contexte)

def a_propos(request):
    contexte = {"titre": "À propos de ce blog"}
    return render(request, "blog/a_propos.html", contexte)


def liste_articles(request):
   articles = Article.objects.filter(statut=Article.Statut.PUBLIE)
   return render(request, "blog/liste.html", {"articles": articles})
 
class ArticleListView(ListView):
    model = Article
    template_name = "blog/liste.html"
    context_object_name = "articles"
    queryset = Article.objects.filter(statut=Article.Statut.PUBLIE)

class ArticleDetailView(DetailView):
    model = Article
    template_name = "blog/detail.html"
    context_object_name = "article"
    slug_field = "slug"
    slug_url_kwarg = "slug" 


def json_articles(request):
    articles = Article.objects.filter(statut=Article.Statut.PUBLIE)
    data = [{"titre": article.titre, "slug": article.slug, "contenu": article.contenu} for article in articles]
    return JsonResponse(data, safe=False)

def detail_article(request, slug):
   #article = get_object_or_404(Article, slug=slug, statut=Article.Statut.PUBLIE)
   try:
        article = Article.objects.get(slug=slug)
        return render(request, "blog/detail.html", {"article": article})
   except Article.DoesNotExist:
        raise Http404("Article introuvable")

   
def articles_par_categorie (request, slug):
    categorie = get_object_or_404(Categorie, slug=slug)
    articles = Article.objects.filter(categorie=categorie, statut=Article.Statut.PUBLIE)
    return render(request, "blog/liste.html", {"articles": articles, "categorie": categorie})

class AProposView(TemplateView):
    template_name = "blog/a_propos.html"
