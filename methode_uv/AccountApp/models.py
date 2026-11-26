from django.contrib.auth.models import AbstractUser
from django.core.validators import MinLengthValidator, RegexValidator
from django.db import models

from .validators import validate_past_date


class User(AbstractUser):
    """Modèle utilisateur personnalisé : point d'extension du projet."""

    pass


class Specialty(models.Model):
    name = models.CharField("nom", max_length=100, unique=True)

    class Meta:
        verbose_name = "spécialité"
        verbose_name_plural = "spécialités"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Doctor(User):
    license_number = models.CharField(
        "numéro d'inscription à l'ordre",
        max_length=6,
        unique=True,
        validators=[MinLengthValidator(6)],
    )
    specialties = models.ManyToManyField(
        Specialty,
        related_name="doctors",
        verbose_name="spécialités",
    )

    class Meta:
        verbose_name = "médecin"
        verbose_name_plural = "médecins"

    def __str__(self):
        return f"Dr {self.get_full_name() or self.username}"


class Patient(User):
    national_id = models.CharField(
        "numéro de CIN",
        max_length=8,
        unique=True,
        validators=[
            RegexValidator(r"^\d{8}$", "Le CIN doit contenir exactement 8 chiffres."),
        ],
    )
    phone = models.CharField(
        "téléphone",
        max_length=8,
        validators=[
            RegexValidator(
                r"^\d{8}$", "Le téléphone doit contenir exactement 8 chiffres."
            ),
        ],
    )
    # Méthode 1 de l'énoncé : validator dédié attaché au champ
    birth_date = models.DateField(
        "date de naissance",
        validators=[validate_past_date],
    )

    class Meta:
        verbose_name = "patient"
        verbose_name_plural = "patients"

    def __str__(self):
        return self.get_full_name() or self.username
