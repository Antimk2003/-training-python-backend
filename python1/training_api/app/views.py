from django.shortcuts import render 
from django.http import HttpResponse

# Create your views here.

def PrintHello(request):
    return HttpResponse("Hello backend" )
    