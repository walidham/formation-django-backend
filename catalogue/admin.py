from django.contrib import admin

from .models import CategorieProduit, Produit


@admin.register(CategorieProduit)
class CategorieProduitAdmin(admin.ModelAdmin):
    list_display = ("nom", "slug")
    prepopulated_fields = {"slug": ("nom",)}


@admin.register(Produit)
class ProduitAdmin(admin.ModelAdmin):
    list_display = ("nom", "categorie", "prix", "stock", "disponible")
    list_filter = ("categorie", "disponible")
    list_editable = ("prix", "stock", "disponible")
    search_fields = ("nom", "description")
    prepopulated_fields = {"slug": ("nom",)}
