from django.shortcuts import render
# from rest_framework.response import Response

# Create your views here.
def empform(request):
    return render(request,"empform.html")
