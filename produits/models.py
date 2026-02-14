from django.db import models

from categorie.models import Categorie


# Create your models here.

class Produit(models.Model):
    nome = models.CharField(max_length=100)
    description = models.TextField()
    prix = models.DecimalField(max_digits=5, decimal_places=2)
    category = models.ForeignKey(Categorie, on_delete=models.CASCADE)
