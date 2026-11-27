from django.urls import path
from django.views.generic import TemplateView
from . import views

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("destinos/", views.destinos, name="destinos"),
    path("destinos/<slug:slug>/", views.destino, name="destino"),
    path("articulos/", views.articulos, name="articulos"),
    path("articulos/<slug:slug>/", views.articulo, name="articulo"),
    path("contacto/", views.contacto, name="contacto"),
    path("privacidad/", TemplateView.as_view(template_name="guia/privacidad.html"), name="privacidad"),
    path("creditos/", TemplateView.as_view(template_name="guia/creditos.html"), name="creditos"),
]
