from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import user, doctor, Patient, Speciality

admin.site.register(user, UserAdmin)
admin.site.register(Speciality)

@admin.register(doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('username', 'first_name', 'last_name', 'phone', 'licence_number')

    def get_readonly_fields(self, request, obj=None):
        return ('licence_number',) if obj else ()

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    def get_readonly_fields(self, request, obj=None):
        return ('national_id',) if obj else ()