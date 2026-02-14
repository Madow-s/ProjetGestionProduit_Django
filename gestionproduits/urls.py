
from django.contrib import admin
from django.urls import path
from categorie.views import *
from produits.views import *


urlpatterns = [
    path('admin/', admin.site.urls),
    path('formCategorie/', categorie, name='formCategorie'),
    path('formProduit/', produits, name='formproduit'),
    path('addCategorie/', addCategorie, name='ajoutCategorie'),
    path('addProduit/', addProduit, name='ajouterProduit'),
    path('editProduit/<int:id>/', editProduit, name='editProduit'),  # formulaire édition
    path('deleteProduit/<int:id>/',deleteProduit, name='deleteProduit'),
    path('editCategorie/<int:id>/', editCategorie, name='editCategorie'),
    path('deleteCategorie/<int:id>/',deleteCategorie, name='deleteCategorie'),
]