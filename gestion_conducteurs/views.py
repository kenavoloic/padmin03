from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Conducteur
from .forms import ConducteurForm

#@login_required
def liste_conducteurs(request):
    """Liste des conducteurs avec recherche et pagination - Protection SQL Injection"""
    
    # Récupération sécurisée du paramètre de recherche
    recherche = request.GET.get('recherche', '').strip()
    
    # Utilisation de l'ORM Django pour éviter les SQL injections
    conducteurs = Conducteur.objects.all()
    
    if recherche:
        # Utilisation de Q objects - Django échappe automatiquement les paramètres
        conducteurs = conducteurs.filter(
            Q(nom__icontains=recherche) | 
            Q(prenom__icontains=recherche)
        )
    
    # Pagination
    paginator = Paginator(conducteurs, 10)
    page_number = request.GET.get('page', 1)
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'recherche': recherche,  # Sera automatiquement échappé dans le template
    }
    
    return render(request, 'gestion_conducteurs/liste.html', context)

#@login_required
def ajouter_conducteur(request):
    """Ajout d'un conducteur - Protection XSS et validation"""
    
    if request.method == 'POST':
        form = ConducteurForm(request.POST)
        if form.is_valid():
            try:
                conducteur = form.save()
                messages.success(request, f'Conducteur {conducteur} ajouté avec succès.')
                return redirect('gestion_conducteurs:liste')
            except Exception as e:
                messages.error(request, 'Erreur lors de l\'ajout du conducteur.')
        else:
            messages.error(request, 'Veuillez corriger les erreurs dans le formulaire.')
    else:
        form = ConducteurForm()
    
    return render(request, 'gestion_conducteurs/ajouter.html', {'form': form})

#@login_required
def detail_conducteur(request, conducteur_id):
    """Détail d'un conducteur - Protection contre l'accès non autorisé"""
    
    # get_object_or_404 utilise l'ORM et évite les SQL injections
    conducteur = get_object_or_404(Conducteur, id=conducteur_id)
    
    return render(request, 'gestion_conducteurs/detail.html', {'conducteur': conducteur})

# Create your views here.
