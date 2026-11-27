from smtplib import SMTPException

from django.conf import settings
from django.contrib import messages
from django.core.mail import EmailMessage
from django.shortcuts import redirect, render

from .forms import ContactoForm
from .models import Articulo


def articulos(request):
    return render(request, 'articulos.html', {'articulos': Articulo.objects.all()})


def contacto(request):
    form = ContactoForm(request.POST if request.method == 'POST' else None)
    if request.method == 'POST' and form.is_valid():
        datos = form.cleaned_data
        correo = EmailMessage(
            subject=f"[Grand Line] {datos['asunto']}",
            body=f"De: {datos['nombre']} <{datos['correo']}>\n\n{datos['mensaje']}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[settings.CONTACTO_DESTINO],
            reply_to=[datos['correo']],
        )
        try:
            correo.send()
        except (OSError, SMTPException):
            form.add_error(None, 'El servidor de correo no pudo enviar el mensaje. Puedes volver a intentarlo.')
        else:
            aviso = 'Correo de demostración guardado en el buzón local.' if settings.CORREO_LOCAL else 'Tu mensaje se ha enviado. Gracias por escribirnos.'
            messages.success(request, aviso)
            return redirect('contacto')
    return render(request, 'contacto.html', {'form': form})
