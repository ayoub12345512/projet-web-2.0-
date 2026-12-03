from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Specialty, Doctor, Patient

@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("username", "first_name", "last_name", "license_number")
    search_fields = ("username", "first_name", "last_name", "license_number")
    filter_horizontal = ("specialties",)

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("username", "first_name", "last_name", "national_id", "phone", "birth_date")
    search_fields = ("username", "first_name", "last_name", "national_id", "phone")

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    """Admin du modèle User : hérite de UserAdmin, donc le mot de passe est toujours haché."""

    # Formulaire de création : on garde les champs de UserAdmin
    # (username, password1, password2) et on ajoute prénom, nom et e-mail.
    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "Informations personnelles",
            {
                "classes": ("wide",),
                "fields": ("first_name", "last_name", "email"),
            },
        ),
    )

