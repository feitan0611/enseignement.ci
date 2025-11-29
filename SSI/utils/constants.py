# utils/constants.py

# Rôles d'utilisateurs
ROLE_PARENT = 'parent'
ROLE_TEACHER = 'teacher'
ROLE_ADMIN = 'admin'

ROLE_CHOICES = [
    (ROLE_PARENT, 'Parent'),
    (ROLE_TEACHER, 'Enseignant'),
    (ROLE_ADMIN, 'Administrateur'),
]

# Statuts de réservation
BOOKING_PENDING = 'pending'
BOOKING_CONFIRMED = 'confirmed'
BOOKING_CANCELLED = 'cancelled'
BOOKING_COMPLETED = 'completed'

BOOKING_STATUS_CHOICES = [
    (BOOKING_PENDING, 'En attente'),
    (BOOKING_CONFIRMED, 'Confirmé'),
    (BOOKING_CANCELLED, 'Annulé'),
    (BOOKING_COMPLETED, 'Terminé'),
]

# Statuts de paiement
PAYMENT_PENDING = 'pending'
PAYMENT_COMPLETED = 'completed'
PAYMENT_FAILED = 'failed'
PAYMENT_REFUNDED = 'refunded'

PAYMENT_STATUS_CHOICES = [
    (PAYMENT_PENDING, 'En attente'),
    (PAYMENT_COMPLETED, 'Complété'),
    (PAYMENT_FAILED, 'Échoué'),
    (PAYMENT_REFUNDED, 'Remboursé'),
]

# Méthodes de paiement
PAYMENT_METHOD_ORANGE = 'orange_money'
PAYMENT_METHOD_MTN = 'mtn_money'
PAYMENT_METHOD_MOOV = 'moov_money'
PAYMENT_METHOD_CARD = 'card'

PAYMENT_METHOD_CHOICES = [
    (PAYMENT_METHOD_ORANGE, 'Orange Money'),
    (PAYMENT_METHOD_MTN, 'MTN Money'),
    (PAYMENT_METHOD_MOOV, 'Moov Money'),
    (PAYMENT_METHOD_CARD, 'Carte Bancaire'),
]

# Statuts de négociation
NEGOTIATION_PENDING = 'pending'
NEGOTIATION_ACCEPTED = 'accepted'
NEGOTIATION_REJECTED = 'rejected'
NEGOTIATION_COUNTER = 'counter'

NEGOTIATION_STATUS_CHOICES = [
    (NEGOTIATION_PENDING, 'En attente'),
    (NEGOTIATION_ACCEPTED, 'Accepté'),
    (NEGOTIATION_REJECTED, 'Refusé'),
    (NEGOTIATION_COUNTER, 'Contre-offre'),
]

# Types de signalements
REPORT_INAPPROPRIATE = 'inappropriate'
REPORT_FRAUD = 'fraud'
REPORT_SPAM = 'spam'
REPORT_OTHER = 'other'

REPORT_TYPE_CHOICES = [
    (REPORT_INAPPROPRIATE, 'Comportement inapproprié'),
    (REPORT_FRAUD, 'Fraude'),
    (REPORT_SPAM, 'Spam'),
    (REPORT_OTHER, 'Autre'),
]

# Types de notifications
NOTIFICATION_BOOKING_REQUEST = 'booking_request'
NOTIFICATION_BOOKING_CONFIRMED = 'booking_confirmed'
NOTIFICATION_BOOKING_CANCELLED = 'booking_cancelled'
NOTIFICATION_MESSAGE = 'message'
NOTIFICATION_PAYMENT_RECEIVED = 'payment_received'
NOTIFICATION_REVIEW_RECEIVED = 'review_received'

NOTIFICATION_TYPE_CHOICES = [
    (NOTIFICATION_BOOKING_REQUEST, 'Demande de réservation'),
    (NOTIFICATION_BOOKING_CONFIRMED, 'Réservation confirmée'),
    (NOTIFICATION_BOOKING_CANCELLED, 'Réservation annulée'),
    (NOTIFICATION_MESSAGE, 'Nouveau message'),
    (NOTIFICATION_PAYMENT_RECEIVED, 'Paiement reçu'),
    (NOTIFICATION_REVIEW_RECEIVED, 'Avis reçu'),
]

# Jours de la semaine
DAY_MONDAY = 'monday'
DAY_TUESDAY = 'tuesday'
DAY_WEDNESDAY = 'wednesday'
DAY_THURSDAY = 'thursday'
DAY_FRIDAY = 'friday'
DAY_SATURDAY = 'saturday'
DAY_SUNDAY = 'sunday'

DAY_CHOICES = [
    (DAY_MONDAY, 'Lundi'),
    (DAY_TUESDAY, 'Mardi'),
    (DAY_WEDNESDAY, 'Mercredi'),
    (DAY_THURSDAY, 'Jeudi'),
    (DAY_FRIDAY, 'Vendredi'),
    (DAY_SATURDAY, 'Samedi'),
    (DAY_SUNDAY, 'Dimanche'),
]

# Notes/Ratings
RATING_CHOICES = [
    (1, '1 étoile'),
    (2, '2 étoiles'),
    (3, '3 étoiles'),
    (4, '4 étoiles'),
    (5, '5 étoiles'),
]
