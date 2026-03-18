from django.shortcuts import render
from django.http import HttpResponse #pagina_web/views.py

# Create your views here.

def visitaPaginaInicio(solicitud):
    return HttpResponse("¡Hola mundo!")