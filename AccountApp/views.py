from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView
from .models import Specialty
# Create your views here. 
def home(req,name):
    return HttpResponse(f"Hello {name} !!!")



#def listeSpecialities(request):
#    liste=Specialty.objects.all()
#    return render(request,"accounts/liste.html",{'specialities':liste})

class ListSpecialityView(ListView):
    model=Specialty
    template_name="accounts/liste.html"
    context_object_name="specialities"

class AddSpecialityView(CreateView):
    model=Specialty
    template_name="accounts/form.html"
    fields='__all__'
    success_url=reverse_lazy("listeSpecialities")

def detailSpeciality(req,id):
    try:
        speciality=Specialty.objects.get(pk=id)
        liste_doc=speciality.doctors.all()
    except Specialty.DoesNotExist:
        raise Http404("This speciality does not exist")
    return render(req,"accounts/detail_speciality.html",{
        "spec":speciality,
        "doctors":liste_doc})