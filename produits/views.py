from django.shortcuts import render , redirect , get_object_or_404
from .models import Produit, Categorie
from django.contrib import messages
from django.core.paginator import Paginator



# Create your views here.

def produits(request):
    produit = Produit.objects.all()
    categorie = Categorie.objects.all()

    paginator = Paginator(produit, 3)
    page = request.GET.get('page')
    produits = paginator.get_page(page)

    return render(request, 'produitForm.html', {'cats': categorie, 'produits': produits} )



def addProduit(request):
    categories = Categorie.objects.all()  # pour remplir le dropdown
    if request.method == "POST":
        nome = request.POST.get('nome')
        description = request.POST.get('description')
        prix = request.POST.get('prix')
        category_id = request.POST.get('category')
        if nome and description and prix and category_id:
            category = Categorie.objects.get(id=category_id)
            Produit.objects.create(nome=nome, description=description, prix=prix, category=category)
            messages.success(request, "Produit ajouté avec succès !")
            return redirect('formproduit')
        else:
            messages.error(request, "Veuillez remplir tous les champs.")

    return render(request, 'ProduitForm.html', {'categories': categories})



def editProduit(request, id):
    # récupère le produit ou 404
    prod = get_object_or_404(Produit, id=id)
    cats = Categorie.objects.all()

    if request.method == "POST":
        # récupère les valeurs du formulaire
        prod.nome = request.POST.get('nome')
        prod.description = request.POST.get('description')
        prod.prix = request.POST.get('prix')
        category_id = request.POST.get('category')
        prod.category = Categorie.objects.get(id=category_id)

        prod.save()  # sauvegarde la modification
    return render(request, 'ProduitEdit.html', {'prod': prod, 'cats': cats})





def deleteProduit(request, id):
    produit = get_object_or_404(Produit, id=id)
    produit.delete()
    messages.success(request, "Produit supprimé avec succès !")
    return redirect('formproduit')


