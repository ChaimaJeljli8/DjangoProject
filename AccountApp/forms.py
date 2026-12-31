from django.contrib.auth.forms import UserCreationForm
from django import forms

from AccountApp.models import Doctor, Patient


class inscriptionPatientForm(UserCreationForm):
    class Meta:
        model = Patient
        fields = ('username', 'first_name', 'last_name', 'email', 'national_id', 'phone', 'birth_date')
        labels = {
            'national_id': 'Identifiant National'
        }
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'})
        }



class inscriptionDoctorForm(UserCreationForm):
    class Meta:
        model = Doctor
        fields = ('username', 'first_name', 'last_name', 'license_number', 'phone')
        labels = {
            'license_number': 'Numéro de licence'
        }
       