from django.db import models
from django.urls import reverse
from django.utils import timezone

from catalogue.utils import slug_unique


class CategorieProduit(models.Model):
    nom = models.CharField(max_length=100, unique=True)
    slug = models.SlugField(unique=True, blank=True)

    class Meta:
        verbose_name = "catégorie de produits"
        verbose_name_plural = "catégories de produits"
        ordering = ["nom"]

    def __str__(self):
        return self.nom

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slug_unique(self, self.nom)
        super().save(*args, **kwargs)


class Produit(models.Model):
    nom = models.CharField(max_length=150)
    slug = models.SlugField(unique=True, blank=True)
    description = models.TextField()
    prix = models.DecimalField("prix (DT)", max_digits=10, decimal_places=3)
    stock = models.PositiveIntegerField(default=0)
    disponible = models.BooleanField(default=True)
    categorie = models.ForeignKey(
        CategorieProduit, on_delete=models.PROTECT, related_name="produits"
    )
    image = models.ImageField(upload_to="produits/", blank=True)
    date_creation = models.DateTimeField(default=timezone.now, editable=False)

    class Meta:
        ordering = ["nom"]

    def __str__(self):
        return self.nom

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slug_unique(self, self.nom)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse("catalogue:detail", kwargs={"slug": self.slug})

    @property
    def en_stock(self):
        return self.disponible and self.stock > 0
