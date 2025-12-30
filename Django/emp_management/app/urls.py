from django.urls import path
from.views import employee_list,employee_create,employee_edit
urlpatterns=[
    path('', employee_list),
    path('add/',employee_create),
    path('edit/',employee_edit),
]