from django.urls import path
from .views import about,contact,form



urlpatterns=[
    path("",about),
    path("contact/",contact),
    path("form/",form),
   
  
]