from django.urls import path
from AccountApp.views import home
from .views import *
from django.contrib.auth.views import LoginView, LogoutView

urlpatterns = [
    path('home/<str:name>',home,name="homePage"),
    #path('specilaities/',listeSpecialities,name="listeSpecialities"),
    path('specilaities/',ListSpecialityView.as_view(),name="listeSpecialities"),
    path('specilaities/<int:id>',detailSpeciality,name="detailSpeciality"),
    path('specilaities/create',AddSpecialityView.as_view(),name="createSpeciality"),
    path('patients/',ListPatientView.as_view(),name="listePatients"),
    path('patients/<int:user_id>/rendezvous', MesRdvs.as_view(), name='listeRendezvousByPatient'),
    path('patients/<int:pk>/rendezvous/update', UpdateRdvView.as_view(), name='updateRendezvousByPatient'),
    path('patients/<int:pk>/rendezvous/delete', DeleteAppointmentView.as_view(), name='deleteRendezvousByPatient'),
    path('login/',LoginView.as_view(
        template_name='accounts/login_form.html'
        ),name="login"),
    path('logout/',LogoutView.as_view(),name="logout"),
    path('patients/register', PatientCreationForm.as_view(), name='patient_register'),
    path('doctors/register', DoctorCreationForm.as_view(), name='doctor_register'),
]