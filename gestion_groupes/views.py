from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import Group, User

@login_required
def index(request):
    """Page d'accueil avec affichage des groupes"""
    groupes = Group.objects.all()
    utilisateurs = User.objects.all()
 
    context = {
        'groupes': groupes,
        'utilisateurs': utilisateurs,
    }
    return render(request, 'gestion_groupes/index.html', context)
