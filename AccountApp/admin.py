from django.contrib import admin

from AppointmentApp.models import Appointment
from django.contrib.auth.admin import UserAdmin
from .models import *



# Register your models here.


#admin.site.register(User)
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    add_fieldsets = UserAdmin.add_fieldsets + (
        (None, {
            "fields": ("first_name", "last_name", "email")
        }),
    )

#class AppointmentStacked(admin.TabularInline):
class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1
    #readonly_fields = ("created_at", "updated_at")
class DoctorPersoClass(admin.ModelAdmin):
    inlines = [AppointmentStacked,]
    list_display = ("username", "license_number", "phone")
    list_filter = ("Specialties",)
    search_fields = ("license_number", "username")
    ordering = ("username",)
    fieldsets = (
        ("Information Personnelle", {
            "fields": ("username", "first_name", "last_name", "email", "phone")
        }),
        ("Information Médecin", {
            "fields": ("license_number", "Specialties")
        }),
    )
admin.site.register(Doctor, DoctorPersoClass)

#admin.site.register(Patient)
@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ( "username","national_id", "phone", "birth_date")
    search_fields = ("username","national_id")
    ordering = ("birth_date",)
    inlines = [AppointmentStacked]

    fieldsets = (
        ("Information Générale", {
            "fields": ("username", "first_name", "last_name", "email", "phone")
        }),
        ("Patient", {
            "fields": ("national_id", "birth_date")
        }),
    )

#admin.site.register(Specialty)
@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ("name",)
    ordering = ("name",)

