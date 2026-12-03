from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import user, doctor, Patient, Speciality
from AppointmentApp.admin import AppointmentInline


# ---------- User ----------
@admin.register(user)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Informations personnelles", {
            "classes": ("wide",),
            "fields": ("first_name", "last_name", "email"),
        }),
    )


# ---------- Speciality ----------
@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)
    ordering = ('name',)


# ---------- Doctor ----------
@admin.register(doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'licence_number', 'phone')
    list_filter = ('specialities',)
    search_fields = ('licence_number', 'last_name', 'first_name')
    ordering = ('last_name',)
    fieldsets = (
        ("Compte", {"fields": ("username", "first_name", "last_name", "email")}),
        ("Médecin", {"fields": ("licence_number", "phone", "specialities")}),
    )

    def get_readonly_fields(self, request, obj=None):
        return ('licence_number',) if obj else ()


# ---------- Patient ----------
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name', 'national_id', 'phone', 'birth_date')
    search_fields = ('last_name', 'first_name', 'national_id')
    ordering = ('last_name',)
    inlines = [AppointmentInline]
    fieldsets = (
        ("Compte", {"fields": ("username", "first_name", "last_name", "email")}),
        ("Patient", {"fields": ("national_id", "phone", "birth_date")}),
    )

    def get_readonly_fields(self, request, obj=None):
        return ('national_id',) if obj else ()