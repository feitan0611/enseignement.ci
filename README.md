# EnseignementConnect - Backend API

## Description
API REST pour la plateforme de mise en relation entre parents et enseignants particuliers (EnseignementConnect).

## Fonctionnalités

- **Authentification** : Inscription/Connexion avec rôles (Parent, Enseignant, Admin)
- **Gestion des profils** : Profils parents et enseignants
- **Réservations** : Système complet de réservation de cours
- **Messagerie** : Conversations et négociation de prix entre parents et enseignants
- **Paiements** : Gestion des paiements et historique
- **Avis et Signalements** : Système d'avis et de signalement
- **Notifications** : Système de notifications pour les utilisateurs

## Installation

### Prérequis
- Python 3.10+
- pip
- virtualenv (recommandé)

### Étapes

1. **Cloner le repository**
```bash
git clone <repository-url>
cd enseignementconnect.ci
```

2. **Créer un environnement virtuel**
```bash
python -m venv venv
# Sur Windows
venv\Scripts\activate
# Sur macOS/Linux
source venv/bin/activate
```

3. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

4. **Configuration**
- Copier `.env.example` en `.env`
- Configurer les variables d'environnement si nécessaire

5. **Effectuer les migrations**
```bash
cd SSI
python manage.py makemigrations
python manage.py migrate
```

6. **Créer un superutilisateur** (optionnel)
```bash
python manage.py createsuperuser
```

7. **Démarrer le serveur**
```bash
python manage.py runserver
```

Le serveur sera disponible à `http://localhost:8000`

## Structure du Projet

```
SSI/
├── accounts/          # Authentification et gestion des utilisateurs
├── core/             # Modèles de base (Sujets, Niveaux, Enfants)
├── booking/          # Gestion des réservations
├── teachers/         # Gestion des enseignants
├── messaging/        # Messagerie et négociations
├── payments/         # Paiements et avis
├── SSI/             # Configuration du projet Django
└── manage.py        # Gestionnaire Django
```

## API Endpoints

### Authentification
- `POST /api/auth/register/` - Inscription
- `POST /api/auth/login/` - Connexion
- `POST /api/auth/logout/` - Déconnexion
- `GET /api/auth/profile/` - Profil utilisateur
- `POST /api/auth/change-password/` - Changement de mot de passe

### Enseignants
- `GET /api/teachers/search/` - Rechercher des enseignants
- `GET /api/teachers/my-subjects/` - Mes matières
- `GET /api/teachers/my-availabilities/` - Mes disponibilités

### Réservations
- `GET /api/bookings/bookings/` - Liste des réservations
- `POST /api/bookings/bookings/` - Créer une réservation
- `POST /api/bookings/bookings/{id}/confirm/` - Confirmer une réservation
- `POST /api/bookings/bookings/{id}/cancel/` - Annuler une réservation

### Messagerie
- `GET /api/messaging/conversations/` - Conversations
- `GET /api/messaging/messages/` - Messages
- `POST /api/messaging/start-conversation/` - Démarrer une conversation

### Paiements
- `GET /api/payments/payments/` - Historique des paiements
- `GET /api/payments/reviews/` - Avis
- `POST /api/payments/reviews/` - Laisser un avis

## Technologies utilisées

- **Django** 5.2.8
- **Django REST Framework** 3.14.0
- **django-cors-headers** 4.3.1
- **django-filter** 24.1
- **Pillow** 12.0.0

## Authentification

L'API utilise l'authentification par Token. Après la connexion, un token est retourné à inclure dans les en-têtes de chaque requête :

```
Authorization: Token <your-token>
```

## Permissions

Trois rôles d'utilisateurs disponibles :
- **Parent** : Peut chercher des enseignants, créer des réservations, laisser des avis
- **Teacher** : Peut gérer ses matières, ses disponibilités, accepter les réservations
- **Admin** : Accès complet à l'administration

## Tests

Lancer les tests :
```bash
python manage.py test
```

## Problèmes courants

### `ModuleNotFoundError: No module named 'django_filters'`
Solution : `pip install django-filter`

### `ImproperlyConfigured: You haven't set the DATABASE_URL`
Solution : Vérifier la configuration `.env` ou `settings.py`

## Support

Pour toute question ou problème, veuillez créer une issue dans le repository.

## Licence

MIT
