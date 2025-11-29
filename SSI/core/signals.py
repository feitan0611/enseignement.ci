# core/signals.py
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.apps import AppConfig

class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'

    def ready(self):
        import core.signals as signals

# Les signaux peuvent être ajoutés ici pour des actions automatiques
# Par exemple, créer des notifications automatiques lors de certains événements

"""
Exemple de signal:

@receiver(post_save, sender=Booking)
def create_booking_notification(sender, instance, created, **kwargs):
    if created:
        from payments.models import Notification
        # Créer une notification pour l'enseignant
        Notification.objects.create(
            user=instance.teacher.user,
            notification_type='booking_request',
            title='Nouvelle demande de réservation',
            message=f'Une nouvelle réservation a été demandée pour {instance.subject.name}',
            related_object_id=instance.id
        )
"""
