
from django.urls import path
from AccountApp.views import home
from .views import *

urlpatterns = [
    path('home/<str:name>',home,name="homePage"),
    #path('specilaities/',listeSpecialities,name="listeSpecialities"),
    path('specilaities/',ListSpecialityView.as_view(),name="listeSpecialities"),
    path('specilaities/<int:id>',detailSpeciality,name="detailSpeciality"),
    path('specilaities/create',AddSpecialityView.as_view(),name="createSpeciality"),
]