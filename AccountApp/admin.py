from django.contrib import admin

from AppointmentApp.models import Appointment

from .models import *



# Register your models here.


admin.site.register(User)

#class AppointmentStacked(admin.TabularInline):
class AppointmentStacked(admin.StackedInline):
    model = Appointment
    extra = 1
    #readonly_fields = ("created_at", "updated_at")
class DoctorPersoClass(admin.ModelAdmin):
    inlines = [AppointmentStacked,]
admin.site.register(Doctor, DoctorPersoClass)

admin.site.register(Patient)
admin.site.register(Specialty)

