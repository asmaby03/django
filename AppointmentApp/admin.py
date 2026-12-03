from django.contrib import admin
from .models import Appointment


# Inline : affiche les rendez-vous dans la fiche d'un patient
class AppointmentInline(admin.StackedInline):
    model = Appointment
    extra = 0


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('doctor', 'patient', 'Appointment_date', 'duration_minutes', 'status')
    search_fields = ('reason', 'doctor__username', 'doctor__last_name',
                     'patient__username', 'patient__last_name', 'patient__national_id')
    list_filter = ('status', 'doctor', 'Appointment_date')