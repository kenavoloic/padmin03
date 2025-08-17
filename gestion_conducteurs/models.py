from django.db import models
from django.core.validators import RegexValidator
from django.utils import timezone
from django.core.exceptions import ValidationError

class Conducteur(models.Model):
    nom = models.CharField(
        max_length=100,
        validators=[
            RegexValidator(
                regex=r'^[a-zA-ZÀ-ÿ\s\-\']+$',
                message='Le nom ne doit contenir que des lettres, espaces, tirets et apostrophes'
            )
        ]
    )
    prenom = models.CharField(
        max_length=100,
        validators=[
            RegexValidator(
                regex=r'^[a-zA-ZÀ-ÿ\s\-\']+$',
                message='Le prénom ne doit contenir que des lettres, espaces, tirets et apostrophes'
            )
        ]
    )
    date_naissance = models.DateField(blank=True, null=True)
    date_embauche = models.DateField(blank=True, null=True)
    
    class Meta:
        verbose_name = "Conducteur"
        verbose_name_plural = "Conducteurs"
        ordering = ['nom', 'prenom']
    
    def __str__(self):
        return f"{self.nom} {self.prenom}"
    
    def clean(self):
        
        
        # Validation date de naissance
        if self.date_naissance and self.date_naissance > timezone.now().date():
            raise ValidationError('La date de naissance ne peut pas être dans le futur')
        
        # Validation date d'embauche
        if self.date_embauche and self.date_embauche > timezone.now().date():
            raise ValidationError('La date d\'embauche ne peut pas être dans le futur')
        
        # Validation âge minimum (18 ans)
        if self.date_naissance and self.date_embauche:
            age_embauche = (self.date_embauche - self.date_naissance).days / 365.25
            if age_embauche < 18:
                raise ValidationError('Le conducteur doit avoir au moins 18 ans à l\'embauche')

