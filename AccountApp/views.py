from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from AccountApp.forms import inscriptionDoctorForm, inscriptionPatientForm
from AppointmentApp.forms import AppointmentForm
from AppointmentApp.models import Appointment
from .models import Doctor, Patient, Specialty
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
# Create your views here. 
def home(req,name):
    return HttpResponse(f"Hello {name} !!!")



#def listeSpecialities(request):
#    liste=Specialty.objects.all()
#    return render(request,"accounts/liste.html",{'specialities':liste})

class ListSpecialityView(LoginRequiredMixin, ListView):
    model=Specialty
    template_name="accounts/liste.html"
    context_object_name="specialities"

class AddSpecialityView(LoginRequiredMixin, CreateView):
    model=Specialty
    template_name="accounts/form.html"
    fields='__all__'
    success_url=reverse_lazy("listeSpecialities")

@login_required
def detailSpeciality(req,id):
    try:
        speciality=Specialty.objects.get(pk=id)
        liste_doc=speciality.doctors.all()
    except Specialty.DoesNotExist:
        raise Http404("This speciality does not exist")
    return render(req,"accounts/detail_speciality.html",{
        "spec":speciality,
        "doctors":liste_doc})


class ListPatientView(LoginRequiredMixin, ListView):
    model=Patient
    template_name="accounts/liste_patient.html"
    context_object_name="patients"


class MesRdvs(LoginRequiredMixin, ListView):
    model=Appointment
    template_name="accounts/RendezVousByPatient.html"
    context_object_name = 'listerendezvous'
    def get_queryset(self):
        self.patient = get_object_or_404(Patient, pk=self.kwargs['user_id'])
        return Appointment.objects.filter(patient=self.patient).select_related('doctor')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient'] = self.patient
        return context


class UpdateRdvView(LoginRequiredMixin, UpdateView):
    model = Appointment
    #fields = ['appointment_date', 'reason']
    form_class = AppointmentForm
    template_name = 'accounts/rdv_Patient_form.html'
    def get_success_url(self):
        return reverse('listeRendezvousByPatient', args=[self.object.patient_id])


class DeleteAppointmentView(LoginRequiredMixin, DeleteView):
    model = Appointment
    template_name = 'accounts/confirm_delete.html'
    def get_success_url(self):
            return reverse('listeRendezvousByPatient', args=[self.object.patient_id])



class PatientCreationForm(CreateView):
    model = Patient
    template_name = 'accounts/forms_patient.html'
    form_class = inscriptionPatientForm
    success_url = reverse_lazy('login')


class DoctorCreationForm(CreateView):
    model = Doctor
    template_name = 'accounts/forms_doctor.html'
    form_class = inscriptionDoctorForm
    success_url = reverse_lazy('login')
