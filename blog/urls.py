from django.urls import path
from . import views

app_name = "blog"          # <- le namespace


urlpatterns = [
    path("", views.ArticleListView.as_view(), name="liste"),
    path("a-propos/", views.AProposView.as_view(), name="a_propos"),
    path("article/<slug:slug>/", views.ArticleDetailView.as_view(), name="detail"),
    path("categorie/<slug:slug>/", views.articles_par_categorie, name="articles_par_categorie"),
    path("blog/api/articles/", views.json_articles, name="json_articles"),
    path("recherche/", views.recherche, name="recherche"),
    path("contact/", views.contact, name="contact"),
    path("add_articles/", views.add_articles, name="add_articles"),
]
