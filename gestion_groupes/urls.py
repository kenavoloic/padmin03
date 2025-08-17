from django.urls import path
from . import views

app_name = 'gestion_groupes'

urlpatterns = [
    path('', views.index, name='index'),
]
