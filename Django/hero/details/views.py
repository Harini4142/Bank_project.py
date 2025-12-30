from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def about(request):
    return render(request,"about.html")
def contact(request):
    return render(request,"contact.html")
def form(request):
    return render(request,"form.html")



# Create your views here.
