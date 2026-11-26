
from django.db import models
from django.utils import timezone
from django.core.exceptions import ValidationError

from AccountApp.models import Doctor,Patient

class Appointment(models.Model):
    reason = models.TextField()
    prescription = models.FileField(
        blank=True, #champs optionnel
        upload_to='prescriptions/'
        )
    
    class Status (models.TextChoices):
        PENDING = "Pending", "En attente"
        ACCEPTED = "Confirmed", "Confirmé"
        REJECTED = "Cancelled", "Annulé"
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.PENDING)
    # Methode 2 directement sans declaration de la classe
    # status = models.CharField(max_length=10, choices=[
    #                                           ("Pending", "En attente"),
    #                                           ("Confirmed", "Confirmé"),
    #                                           ("Cancelled", "Annulé")], 
    #                                           default=Status.PENDING)
    
    duration_minutes = models.PositiveIntegerField(default=30)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    appointment_date = models.DateTimeField()
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='appointments')
    #patient = models.ForeignKey('AccountApp.Patient', on_delete=models.CASCADE, related_name='appointments')
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')

    def clean(self):
        modified_date = self._state.adding or (
            Appointment.objects.filter(
                pk=self.pk, 
                appointment_date=self.appointment_date
            ).exists()
        )
        if modified_date and self.appointment_date <= timezone.now():
            raise ValidationError("La date du rendez-vous doit être postérieure à la date d'aujourd'hui.")

    
    class Meta:
        ordering = ["-appointment_date"]
        constraints = [
            models.UniqueConstraint(
                fields=["doctor", "appointment_date"],
                name='unicite_patient-doctor-date',
                violation_error_message="ce docteur possède déjà un rendez-vous avec cette date"
            )
        ]


    def __str__(self):
        return f"Le rendez-vous est pour la raison : {self.reason} "
    