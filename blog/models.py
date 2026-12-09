from django.db import models
from django.utils import timezone

# Create your models here.
class Categorie(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)
 
    class Meta:
        verbose_name_plural = "catégories"
        ordering = ["nom"]
 
    def __str__(self):
        return self.nom
 

class Etiquette(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True)

    class Meta:
        verbose_name_plural = "étiquettes"
        ordering = ["nom"]

    def __str__(self):
        return self.nom


class Article(models.Model):
    class Statut(models.TextChoices):
        BROUILLON = "BR", "Brouillon"
        PUBLIE = "PB", "Publié"
 
    titre = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    contenu = models.TextField()
    categorie = models.ForeignKey(
        Categorie, on_delete=models.CASCADE, related_name="articles"
    )
    etiquettes = models.ManyToManyField(Etiquette, blank=True, related_name="articles")
    statut = models.CharField(
        max_length=2, choices=Statut.choices, default=Statut.BROUILLON
    )
    date_creation = models.DateTimeField(auto_now_add=True)
    date_publication = models.DateTimeField(default=timezone.now)
    auteur = models.CharField(max_length=100, default="Anonyme")
    image = models.ImageField(upload_to="articles/", blank=True, null=True)
    class Meta:
        ordering = ["-date_publication"]
 
    def __str__(self):
        return self.titre
