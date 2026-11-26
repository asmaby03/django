from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import FileExtensionValidator
from django.utils import timezone

# Create your models here.
class status(models.TextChoices):
    PENDING = 'Pending','pending'
    CONFIRMED = 'Confirmed','confirmed'
    CANCELED = 'Canceled','canceled'


class Appointment(models.Model):
    reason = models.TextField()
    prescription = models.FileField(
        upload_to='prescriptions/',
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=['pdf'])],
    )
    duration_minutes = models.PositiveIntegerField(default=30)
    Appointment_date = models.DateTimeField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=10, choices=status.choices, default=status.PENDING)
    doctor = models.ForeignKey('AccountApp.doctor', on_delete=models.CASCADE, null=True)
    patient = models.ForeignKey('AccountApp.patient', on_delete=models.CASCADE, null=True)

    class Meta:
        ordering = ['Appointment_date']
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'Appointment_date'],
                name='unique_doctor_appointment_date',
            ),
        ]

    def clean(self):
        super().clean()
        if self.Appointment_date is None:
            return
        # Vérifier seulement à la création ou si la date a été modifiée
        date_changed = True
        if self.pk:
            old = Appointment.objects.filter(pk=self.pk).values_list('Appointment_date', flat=True).first()
            date_changed = old != self.Appointment_date
        if date_changed and self.Appointment_date <= timezone.now():
            raise ValidationError({'Appointment_date': "La date du rendez-vous doit être postérieure à maintenant."})