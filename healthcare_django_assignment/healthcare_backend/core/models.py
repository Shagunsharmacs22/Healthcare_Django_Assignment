from django.conf import settings
from django.db import models
from django.core.validators import MinValueValidator

User = settings.AUTH_USER_MODEL

class TimeStampedModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True

class Patient(TimeStampedModel):
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="patients")
    first_name = models.CharField(max_length=120)
    last_name = models.CharField(max_length=120, blank=True)
    email = models.EmailField(blank=True)
    age = models.PositiveIntegerField(validators=[MinValueValidator(0)])
    gender = models.CharField(max_length=20, blank=True)
    notes = models.TextField(blank=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.first_name} {self.last_name}".strip()

class Doctor(TimeStampedModel):
    first_name = models.CharField(max_length=120)
    last_name = models.CharField(max_length=120, blank=True)
    email = models.EmailField(unique=True)
    specialty = models.CharField(max_length=120)

    class Meta:
        ordering = ["first_name", "last_name"]

    def __str__(self):
        return f"Dr. {self.first_name} {self.last_name}".strip()

class PatientDoctor(TimeStampedModel):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name="doctor_links")
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name="patient_links")

    class Meta:
        unique_together = ("patient", "doctor")
        verbose_name = "Patient–Doctor Mapping"
        verbose_name_plural = "Patient–Doctor Mappings"

    def __str__(self):
        return f"{self.patient} ↔ {self.doctor}"
