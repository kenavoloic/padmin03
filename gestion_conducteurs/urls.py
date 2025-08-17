from django.urls import path
from . import views

app_name = 'gestion_conducteurs'

urlpatterns = [
    path('', views.liste_conducteurs, name='liste'),
    path('ajouter/', views.ajouter_conducteur, name='ajouter'),
    path('<int:conducteur_id>/', views.detail_conducteur, name='detail'),
]
