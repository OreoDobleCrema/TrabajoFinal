import logging
from smtplib import SMTPException

from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_http_methods

from .forms import ContactoForm
from .models import Articulo, Destino

logger = logging.getLogger(__name__)


def inicio(request):
    destinos = Destino.objects.filter(publicado=True)
    portada = list(destinos.filter(portada=True)[:5])
    destacados = destinos.exclude(pk__in=[d.pk for d in portada])[:3]
    articulos = Articulo.objects.filter(publicado=True).select_related("destino")[:3]
    return render(request, "guia/inicio.html", {
        "portada": portada, "destacados": destacados, "articulos": articulos,
    })


def destinos(request):
    categoria = request.GET.get("categoria", "")
    catalogo = Destino.objects.filter(publicado=True)
    if categoria in Destino.Categoria.values:
        catalogo = catalogo.filter(categoria=categoria)
    else:
        categoria = ""
    return render(request, "guia/destinos.html", {
        "destinos": catalogo, "categorias": Destino.Categoria.choices, "seleccion": categoria,
    })


def destino(request, slug):
    lugar = get_object_or_404(Destino, slug=slug, publicado=True)
    return render(request, "guia/destino.html", {
        "destino": lugar, "articulos": lugar.articulos.filter(publicado=True),
    })


def articulos(request):
    lista = Articulo.objects.filter(publicado=True).select_related("destino")
    return render(request, "guia/articulos.html", {"articulos": lista})


def articulo(request, slug):
    nota = get_object_or_404(Articulo.objects.select_related("destino"), slug=slug, publicado=True)
    return render(request, "guia/articulo.html", {"articulo": nota})


@require_http_methods(["GET", "POST"])
def contacto(request):
    form = ContactoForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        datos = form.cleaned_data
        correo = EmailMessage(
            subject=f"[Rumbo Quisqueya] {datos['asunto']}",
            body=f"De {datos['nombre']} <{datos['correo']}>\n\n{datos['mensaje']}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[settings.CONTACTO_DESTINO],
            reply_to=[datos["correo"]],
        )
        try:
            entregados = correo.send(fail_silently=False)
        except (SMTPException, OSError):
            logger.warning("El servicio de correo no pudo aceptar un mensaje.")
            entregados = 0
        if entregados:
            aviso = ("El mensaje se guardó en el buzón local de demostración."
                     if settings.MODO_CORREO == "archivo"
                     else "El servidor de correo aceptó tu mensaje para el equipo.")
            messages.success(request, aviso)
            return redirect("contacto")
        form.add_error(None, "El mensaje no se pudo enviar. Tus datos siguen en el formulario para que puedas reintentar.")
    return render(request, "guia/contacto.html", {
        "form": form, "redes": settings.REDES, "modo_demo": settings.MODO_CORREO == "archivo",
    })
