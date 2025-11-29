from django.db import models
from accounts.models import ParentProfile, TeacherProfile
from core.models import Subject, Child
from messaging.models import Conversation

class Booking(models.Model):
    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('confirmed', 'Confirmé'),
        ('cancelled', 'Annulé'),
        ('completed', 'Terminé'),
    ]
    parent = models.ForeignKey(ParentProfile, on_delete=models.CASCADE)
    teacher = models.ForeignKey(TeacherProfile, on_delete=models.CASCADE)
    child = models.ForeignKey(Child, on_delete=models.CASCADE)
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE)
    scheduled_date = models.DateTimeField()
    duration_hours = models.DecimalField(max_digits=4, decimal_places=2, default=1.0)
    agreed_price = models.DecimalField(max_digits=8, decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    conversation = models.ForeignKey(Conversation, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"Réservation: {self.child.first_name} - {self.teacher.user.get_full_name()}"

class Session(models.Model):
    booking = models.OneToOneField(Booking, on_delete=models.CASCADE)
    actual_date = models.DateTimeField()
    actual_duration = models.DecimalField(max_digits=4, decimal_places=2)
    notes = models.TextField(blank=True)
    is_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Séance: {self.booking.child.first_name} - {self.actual_date}"
# Create your models here.
