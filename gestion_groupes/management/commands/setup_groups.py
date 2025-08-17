from django.core.management.base import BaseCommand
from django.contrib.auth.models import User, Group
from django.db import transaction

class Command(BaseCommand):
    help = 'Setup initial groups and superuser'

    def add_arguments(self, parser):
        parser.add_argument(
            '--admin-username',
            default='admin',
            help='Username for the superuser (default: admin)'
        )
        parser.add_argument(
            '--admin-email',
            default='admin@example.com',
            help='Email for the superuser'
        )
        parser.add_argument(
            '--admin-password',
            default='admin123',
            help='Password for the superuser (default: admin123)'
        )

    def handle(self, *args, **options):
        with transaction.atomic():
            try:
                # Création des groupes requis
                groups_to_create = ['gestion', 'Rouge', 'Vert', 'Bleu', 'Jaune']
                created_groups = []
                
                for group_name in groups_to_create:
                    group, created = Group.objects.get_or_create(name=group_name)
                    if created:
                        created_groups.append(group_name)
                        self.stdout.write(
                            self.style.SUCCESS(f'✓ Groupe "{group_name}" créé')
                        )
                    else:
                        self.stdout.write(
                            self.style.WARNING(f'○ Groupe "{group_name}" existe déjà')
                        )
                
                # Création du superutilisateur si n'existe pas
                admin_username = options['admin_username']
                
                if not User.objects.filter(username=admin_username).exists():
                    admin_user = User.objects.create_superuser(
                        username=admin_username,
                        email=options['admin_email'],
                        password=options['admin_password']
                    )
                    
                    # Ajout au groupe gestion
                    gestion_group = Group.objects.get(name='gestion')
                    admin_user.groups.add(gestion_group)
                    
                    self.stdout.write(
                        self.style.SUCCESS(
                            f'✓ Superutilisateur "{admin_username}" créé et ajouté au groupe gestion'
                        )
                    )
                else:
                    self.stdout.write(
                        self.style.WARNING(
                            f'○ Utilisateur "{admin_username}" existe déjà'
                        )
                    )
                
                # Affichage du résumé
                self.stdout.write('\n' + '='*50)
                self.stdout.write(self.style.SUCCESS('SETUP TERMINÉ'))
                self.stdout.write('='*50)
                self.stdout.write(f'Groupes disponibles: {", ".join(groups_to_create)}')
                self.stdout.write(f'Superutilisateur: {admin_username}')
                self.stdout.write(f'Mot de passe: {options["admin_password"]}')
                self.stdout.write(f'URL admin: http://localhost:8000/admin/')
                self.stdout.write('='*50)
                
            except Exception as e:
                self.stdout.write(
                    self.style.ERROR(f'Erreur lors du setup: {str(e)}')
                )
                raise

# =============================================================================
# Instructions d'utilisation
# =============================================================================

"""
Utilisation de la commande:

1. Après avoir créé le projet et fait les migrations:
   python manage.py makemigrations
   python manage.py migrate

2. Exécuter la commande de setup:
   python manage.py setup_groups

3. Ou avec des paramètres personnalisés:
   python manage.py setup_groups --admin-username=superadmin --admin-password=motdepasse123

4. Démarrer le serveur:
   python manage.py runserver

5. Se connecter avec:
   - Username: admin (ou celui spécifié)
   - Password: admin123 (ou celui spécifié)
"""
