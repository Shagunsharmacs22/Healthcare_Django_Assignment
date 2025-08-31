from django.contrib import admin
from .models import Patient, Doctor, PatientDoctor

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("id", "first_name", "last_name", "age", "owner", "created_at")
    search_fields = ("first_name", "last_name", "email")

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("id", "first_name", "last_name", "email", "specialty")
    search_fields = ("first_name", "last_name", "email", "specialty")

@admin.register(PatientDoctor)
class PatientDoctorAdmin(admin.ModelAdmin):
    list_display = ("id", "patient", "doctor", "created_at")
    list_select_related = ("patient", "doctor")
