import re
from django import forms
from django.core.exceptions import ValidationError
from .models import Article

 
def valider_sans_lien(valeur):
    if "http://" in valeur or "https://" in valeur:
        raise ValidationError("Les liens ne sont pas autorisés dans le message.")
 
 
class ContactForm(forms.Form):
    nom = forms.CharField(label="Nom complet", max_length=100)
    email = forms.EmailField(label="Adresse e-mail")
    sujet = forms.CharField(label="Sujet", max_length=150)
    message = forms.CharField(
        label="Message", min_length=10,
        widget=forms.Textarea(attrs={"rows": 6}),
        validators=[valider_sans_lien],
    )
 
    # Validation d'un champ
    def clean_nom(self):
        nom = self.cleaned_data["nom"].strip()
        if not re.fullmatch(r"[A-Za-zÀ-ÿ' -]+", nom):
            raise ValidationError("Le nom ne doit contenir que des lettres.")
        return nom.title()
 
    # Validation croisée
    def clean(self):
        donnees = super().clean()
        sujet = donnees.get("sujet", "")
        message = donnees.get("message", "")
        if sujet and message and sujet.lower() == message.lower():
            raise ValidationError("Le message doit être différent du sujet.")
        return donnees


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ["titre", "slug", "contenu", "categorie", "statut"]
        widgets = {"contenu": forms.Textarea(attrs={"rows": 10})}
 
    def clean_titre(self):
        titre = self.cleaned_data["titre"]
        if len(titre) < 5:
            raise forms.ValidationError("Le titre est trop court.")
        return titre
