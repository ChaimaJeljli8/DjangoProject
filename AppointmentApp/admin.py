from django.contrib import admin
from .models import Appointment


# Register your models here. sans personnalisation de l'affichage de l'admin
# admin.site.register(Appointment) 


#M2: personnalisation de l'affichage de l'admin en utilisant la classe ModelAdmin 
#class AppointmentAdminPers(admin.ModelAdmin):
#    list_display = ("reason", "status", "duration_minutes", "appointment_date")
#admin.site.register(Appointment, AppointmentAdminPers)

@admin.action(description="make them confirmed")
def confirmed_appointment(model,req,queryset):
    queryset.update(status="Confirmed")
@admin.action(description="make them rejected")
def Rejected_appointment(model,req,queryset):
    queryset.update(status="Cancelled")

#M3 :definir une classe pour personnaliser l'affichage de l'admin
@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    actions = [confirmed_appointment, Rejected_appointment]
    list_display = ("reason", "status", "duration_minutes", "appointment_date")
    list_filter = ("status", "appointment_date")
    list_editable = ("status",)
    search_fields = ("status", "reason")
    ordering = ("-appointment_date",)
    list_per_page = 2
    fieldsets = (
        ('Description', {
            'fields': ("reason", "status","prescription" )
            }),
        ('Date + Duration', {
            'fields': ("appointment_date", "duration_minutes")
            }),
        ('Patients/Doctors', {
            'fields': ("doctor", "patient")
            }),
        ('Plannification', {
            'fields': ("created_at", "updated_at")
            })
    )
    readonly_fields = ("created_at", "updated_at")
