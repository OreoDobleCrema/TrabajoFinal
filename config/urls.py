from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView

from bitacora import views

urlpatterns = [
    path('', TemplateView.as_view(template_name='index.html'), name='index'),
    path('articulos/', views.articulos, name='articulos'),
    path('enlaces/', TemplateView.as_view(template_name='enlaces.html'), name='enlaces'),
    path('contacto/', views.contacto, name='contacto'),
    path('privacidad/', TemplateView.as_view(template_name='privacidad.html'), name='privacidad'),
    path('admin/', admin.site.urls),
]
