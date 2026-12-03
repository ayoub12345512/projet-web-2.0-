from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Specialty, Doctor, Patient

# Section « Compte » commune à Doctor et Patient.
# Ces champs viennent de User (héritage) : on ne les redéclare pas dans les
# modèles, on se contente de les placer ici, une seule fois, pour les deux admins.
COMPTE_FIELDSET = (
    "Compte",
    {"fields": ("username", "first_name", "last_name", "email", "is_active")},
)

@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("username", "first_name", "last_name", "license_number")
    search_fields = ("username", "first_name", "last_name", "license_number")
    filter_horizontal = ("specialties",)
   
    fieldsets = (
        COMPTE_FIELDSET,
        ("Médecin", {"fields": ("license_number", "specialties")}),
    )

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("username", "first_name", "last_name", "national_id", "phone", "birth_date")
    search_fields = ("username", "first_name", "last_name", "national_id", "phone")
    fieldsets = (
        COMPTE_FIELDSET,
        ("Patient", {"fields": ("national_id", "phone", "birth_date")}),
    )

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    """Admin du modèle User : hérite de UserAdmin, donc le mot de passe est toujours haché."""

    add_fieldsets = UserAdmin.add_fieldsets + (
        (
            "Informations personnelles",
            {
                "classes": ("wide",),
                "fields": ("first_name", "last_name", "email"),
            },
        ),
    )

