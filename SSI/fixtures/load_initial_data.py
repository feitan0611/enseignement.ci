# fixtures/load_initial_data.py
"""
Script pour charger les données initiales dans la base de données.
Utilisation: python manage.py shell < fixtures/load_initial_data.py
"""

from core.models import Subject, GradeLevel
from accounts.models import User, TeacherProfile, ParentProfile

# Créer les sujets
subjects_data = [
    {'name': 'Mathématiques', 'description': 'Cours de mathématiques pour tous les niveaux'},
    {'name': 'Français', 'description': 'Cours de français et littérature'},
    {'name': 'Anglais', 'description': 'Cours d\'anglais et langues'},
    {'name': 'Physique', 'description': 'Cours de physique et sciences'},
    {'name': 'Chimie', 'description': 'Cours de chimie'},
    {'name': 'Histoire-Géographie', 'description': 'Cours d\'histoire et géographie'},
    {'name': 'Biologie', 'description': 'Cours de biologie'},
    {'name': 'Informatique', 'description': 'Cours d\'informatique et programmation'},
]

for subject_data in subjects_data:
    Subject.objects.get_or_create(**subject_data)

print("✓ Sujets créés")

# Créer les niveaux d'études
grades_data = [
    {'name': 'Primaire', 'description': 'École primaire'},
    {'name': '6ème-5ème', 'description': 'Cycle 3'},
    {'name': '4ème-3ème', 'description': 'Cycle 4'},
    {'name': '2nde', 'description': 'Seconde'},
    {'name': '1ère', 'description': 'Première'},
    {'name': 'Terminale', 'description': 'Terminale'},
    {'name': 'Universitaire', 'description': 'Enseignement supérieur'},
]

for grade_data in grades_data:
    GradeLevel.objects.get_or_create(**grade_data)

print("✓ Niveaux d'étude créés")

# Créer un utilisateur admin
admin_user, created = User.objects.get_or_create(
    username='admin',
    defaults={
        'email': 'admin@enseignementconnect.ci',
        'first_name': 'Admin',
        'last_name': 'System',
        'role': 'admin',
        'phone_number': '+33600000000',
        'is_staff': True,
        'is_superuser': True
    }
)
if created:
    admin_user.set_password('admin123')
    admin_user.save()
    print("✓ Admin créé (username: admin, password: admin123)")
else:
    print("✓ Admin existe déjà")

print("\n✓ Données initiales chargées avec succès!")
