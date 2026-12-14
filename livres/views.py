from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import EmpruntForm, LivreForm
from .models import Livre


def liste_livres(request):
    livres = Livre.objects.filter(disponible=True).order_by('titre')
    return render(request, 'livres/liste_livres.html', {'livres': livres})


def detail_livre(request, livre_id):
    livre = get_object_or_404(Livre, pk=livre_id)
    emprunts = livre.emprunts.order_by('-date_emprunt')
    return render(request, 'livres/detail_livre.html', {'livre': livre, 'emprunts': emprunts})


def ajouter_livre(request):
    if request.method == 'POST':
        form = LivreForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Livre ajouté avec succès.")
            return redirect('liste_livres')
    else:
        form = LivreForm()
    return render(request, 'livres/ajouter_livre.html', {'form': form})


def update_livre(request, livre_id):
    livre = get_object_or_404(Livre, pk=livre_id)
    if request.method == 'POST':
        form = LivreForm(request.POST, instance=livre)
        if form.is_valid():
            form.save()
            messages.success(request, "Livre modifié avec succès.")
            return redirect('detail_livre', livre_id=livre.id)
    else:
        form = LivreForm(instance=livre)
    return render(request, 'livres/update_livre.html', {'form': form, 'livre': livre})


def livres_non_disponibles(request):
    livres = Livre.objects.filter(disponible=False).order_by('titre')
    return render(request, 'livres/livres_non_disponibles.html', {'livres': livres})


def emprunter_livre(request, livre_id):
    livre = get_object_or_404(Livre, pk=livre_id)
    if not livre.disponible:
        messages.error(request, "Ce livre n'est pas disponible.")
        return redirect('detail_livre', livre_id=livre.id)
    if request.method == 'POST':
        form = EmpruntForm(request.POST)
        if form.is_valid():
            emprunt = form.save(commit=False)
            emprunt.livre = livre
            emprunt.save()
            livre.disponible = False
            livre.save()
            messages.success(request, f"« {livre.titre} » emprunté par {emprunt.nom_emprunteur}.")
            return redirect('liste_livres')
    else:
        form = EmpruntForm()
    return render(request, 'livres/emprunter_livre.html', {'form': form, 'livre': livre})
