from django.urls import path
from .views import empform

urlpatterns=[
    path("",empform,name='empform'),
]
