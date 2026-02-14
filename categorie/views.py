from django.shortcuts import render , redirect , get_object_or_404
from django.contrib import messages  # pour afficher un message de succès

# Create your views here.

from .models import Categorie


def categorie(request):
    categorie = Categorie.objects.all()
    return render(request, 'categorieForm.html', {'categorie':categorie} )



def addCategorie(request):
    if request.method == "POST":
        nome = request.POST.get('nome')
        description = request.POST.get('description')
        Categorie.objects.create(nome=nome,description=description)
    return redirect('formCategorie')



def editCategorie(request, id):
    # Récupère la catégorie ou 404
    cat = get_object_or_404(Categorie, id=id)

    if request.method == "POST":
        cat.nome = request.POST.get('nome')
        cat.description = request.POST.get('description')
        cat.save()
        messages.success(request, "Catégorie modifiée avec succès !")
        return redirect('formCategorie')

    return render(request, 'categorieEdit.html', {'cat': cat})


def deleteCategorie(request, id):
    cat = get_object_or_404(Categorie, id=id)
    cat.delete()
    messages.success(request, "Catégorie supprimée avec succès !")
    return redirect('ajoutCategorie')



