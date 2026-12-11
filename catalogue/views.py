from django.db.models import Q
from django.shortcuts import get_object_or_404
from django.views.generic import  ListView

from .models import CategorieProduit, Produit

TRIS = {
    "nom": "nom",
    "prix": "prix",
    "-prix": "-prix",
    "recent": "-date_creation",
}

# Create your views here.
class ProduitListView(ListView):
    model = Produit
    template_name = "catalogue/liste.html"
    context_object_name = "produits"
    paginate_by = 9

    def get_queryset(self):
        qs = Produit.objects.filter(disponible=True).select_related("categorie")
        q = self.request.GET.get("q", "").strip()
        cat = self.request.GET.get("categorie", "").strip()
        tri = self.request.GET.get("tri", "nom")
        if q:
            qs = qs.filter(Q(nom__icontains=q) | Q(description__icontains=q))
        if cat:
            qs = qs.filter(categorie__slug=cat)
        return qs.order_by(TRIS.get(tri, "nom"))

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        params = self.request.GET.copy()
        params.pop("page", None)
        ctx.update(
            q=self.request.GET.get("q", "").strip(),
            categorie_active=self.request.GET.get("categorie", ""),
            tri=self.request.GET.get("tri", "nom"),
            categories_produits=CategorieProduit.objects.all(),
            querystring="&" + params.urlencode() if params else "",
        )
        return ctx

