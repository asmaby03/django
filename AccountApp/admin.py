from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import user, doctor, Patient, Speciality

admin.site.register(user, UserAdmin)


@admin.register(Speciality)
class SpecialityAdmin(admin.ModelAdmin):
    list_display = ('name',)
    search_fields = ('name',)


@admin.register(doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('username', 'first_name', 'last_name', 'phone', 'licence_number')
    search_fields = ('username', 'first_name', 'last_name', 'licence_number')
    list_filter = ('specialities',)

    def get_readonly_fields(self, request, obj=None):
        return ('licence_number',) if obj else ()


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('username', 'first_name', 'last_name', 'phone', 'national_id', 'birth_date')
    search_fields = ('username', 'first_name', 'last_name', 'national_id')
    list_filter = ('birth_date',)

    def get_readonly_fields(self, request, obj=None):
        return ('national_id',) if obj else ()