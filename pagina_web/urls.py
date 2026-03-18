#pagina_web/urls.py
from django.urls import path
from .views import visitaPaginaInicio

urlpatterns = [
    path('', visitaPaginaInicio, name='paginaInicio'),
]
