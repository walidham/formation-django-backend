from django.urls import path
from . import views

app_name = "catalogue"          # <- le namespace


urlpatterns = [
   path("", views.ProduitListView.as_view(), name="liste"),
]
