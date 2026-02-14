from django.contrib import admin

from categorie.models import Categorie


# Register your models here.
@admin.register(Categorie)
class Categorie(admin.ModelAdmin):
    list_display = ('nome', 'description')
