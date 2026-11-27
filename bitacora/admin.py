from django.contrib import admin

from .models import Articulo


@admin.register(Articulo)
class ArticuloAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'categoria']
    list_filter = ['categoria']
    search_fields = ['titulo', 'resumen', 'cuerpo']


admin.site.site_header = 'Rumbo al Grand Line'
admin.site.login_template = 'acceso.html'
