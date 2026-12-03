from django.contrib import admin
from .models import Appointment

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ("patient", "doctor", "appointment_date")
    list_filter = ("status",)
    search_fields = ("patient__username", "doctor__username")
    date_hierarchy = "appointment_date"
