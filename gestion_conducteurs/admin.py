from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Conducteur

@admin.register(Conducteur)
class ConducteurAdmin(admin.ModelAdmin):
    list_display = ('nom', 'prenom', 'date_naissance', 'date_embauche')
    list_filter = ('date_embauche',)
    search_fields = ('nom', 'prenom')
    ordering = ('nom', 'prenom')
