from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone
from .models import Conducteur

class ConducteurForm(forms.ModelForm):
    class Meta:
        model = Conducteur
        fields = ['nom', 'prenom', 'date_naissance', 'date_embauche']
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Nom du conducteur'
            }),
            'prenom': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Prénom du conducteur'
            }),
            'date_naissance': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-input'
            }),
            'date_embauche': forms.DateInput(attrs={
                'type': 'date',
                'class': 'form-input'
            }),
        }
        labels = {
            'nom': 'Nom',
            'prenom': 'Prénom',
            'date_naissance': 'Date de naissance',
            'date_embauche': 'Date d\'embauche',
        }
    
    def clean_nom(self):
        nom = self.cleaned_data.get('nom')
        if nom:
            # Nettoie le nom (protection XSS basique)
            nom = nom.strip()
            if len(nom) < 2:
                raise ValidationError('Le nom doit contenir au moins 2 caractères')
        return nom
    
    def clean_prenom(self):
        prenom = self.cleaned_data.get('prenom')
        if prenom:
            # Nettoie le prénom (protection XSS basique)
            prenom = prenom.strip()
            if len(prenom) < 2:
                raise ValidationError('Le prénom doit contenir au moins 2 caractères')
        return prenom
    
    def clean_date_naissance(self):
        date_naissance = self.cleaned_data.get('date_naissance')
        if date_naissance:
            if date_naissance > timezone.now().date():
                raise ValidationError('La date de naissance ne peut pas être dans le futur')
            
            # Vérification âge minimum (16 ans pour pouvoir être embauché à 18 ans)
            age = (timezone.now().date() - date_naissance).days / 365.25
            if age < 16:
                raise ValidationError('Le conducteur doit avoir au moins 16 ans')
            
        return date_naissance
    
    def clean_date_embauche(self):
        date_embauche = self.cleaned_data.get('date_embauche')
        if date_embauche:
            if date_embauche > timezone.now().date():
                raise ValidationError('La date d\'embauche ne peut pas être dans le futur')
        return date_embauche
