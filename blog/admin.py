from django.contrib import admin
from .models import Categorie, Article, Etiquette

# Register your models here.
@admin.register(Categorie)
class CategorieAdmin(admin.ModelAdmin):
    list_display = ("nom", "slug")
    prepopulated_fields = {"slug": ("nom",)}
 
 
@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("titre", "categorie", "statut", "date_publication")
    list_filter = ("statut", "categorie")
    search_fields = ("titre", "contenu")
    prepopulated_fields = {"slug": ("titre",)}

@admin.register(Etiquette)
class EtiquetteAdmin(admin.ModelAdmin):
    list_display = ("nom", "slug")
    prepopulated_fields = {"slug": ("nom",)}
