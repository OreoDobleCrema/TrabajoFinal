from django.contrib import admin
from .models import Articulo, Destino

admin.site.site_header = "Administración de Rumbo Quisqueya"
admin.site.site_title = "Rumbo Quisqueya"
admin.site.index_title = "Contenido del sitio"
admin.site.login_template = "guia/registro/login.html"


@admin.register(Destino)
class DestinoAdmin(admin.ModelAdmin):
    list_display = ("nombre", "provincia", "categoria", "orden", "portada", "publicado")
    list_filter = ("categoria", "portada", "publicado")
    list_editable = ("orden", "portada", "publicado")
    search_fields = ("nombre", "provincia", "resumen")
    prepopulated_fields = {"slug": ("nombre",)}


@admin.register(Articulo)
class ArticuloAdmin(admin.ModelAdmin):
    list_display = ("titulo", "destino", "fecha", "publicado")
    list_filter = ("publicado", "fecha")
    search_fields = ("titulo", "cuerpo")
    prepopulated_fields = {"slug": ("titulo",)}
