from pathlib import Path
from smtplib import SMTPException
from tempfile import TemporaryDirectory
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core import mail
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Articulo, Destino


class GuiaTests(TestCase):
    def test_paginas_y_elementos_compartidos(self):
        self.assertEqual(Destino.objects.count(), 6)
        self.assertEqual(Articulo.objects.count(), 3)
        rutas = [reverse(nombre) for nombre in (
            "inicio", "destinos", "articulos", "contacto", "privacidad", "creditos", "acceso",
        )]
        rutas += [Destino.objects.first().get_absolute_url(), Articulo.objects.first().get_absolute_url()]
        for ruta in rutas:
            with self.subTest(ruta=ruta):
                respuesta = self.client.get(ruta)
                self.assertContains(respuesta, 'class="rq-cabecera"')
                self.assertContains(respuesta, 'class="rq-pie"')
                self.assertContains(respuesta, 'name="description"')

    def test_el_filtro_y_la_publicacion_usan_la_base_de_datos(self):
        costa = self.client.get(reverse("destinos"), {"categoria": "costa"})
        self.assertEqual(len(costa.context["destinos"]), 2)
        lugar = Destino.objects.get(slug="playa-rincon")
        lugar.publicado = False
        lugar.save()
        self.assertNotContains(self.client.get(reverse("inicio")), lugar.nombre)
        self.assertNotContains(self.client.get(reverse("destinos")), lugar.nombre)
        self.assertEqual(self.client.get(lugar.get_absolute_url()).status_code, 404)
        nota = Articulo.objects.first()
        nota.publicado = False
        nota.save()
        self.assertEqual(self.client.get(nota.get_absolute_url()).status_code, 404)

    def test_login_protege_el_panel_y_permite_editar(self):
        panel = reverse("admin:index")
        self.assertEqual(self.client.get(panel).status_code, 302)
        datos = {"username": "editor_prueba", "password": "clave-solo-para-test"}
        usuario = get_user_model().objects.create_user(**datos)
        self.assertEqual(self.client.post(reverse("acceso"), datos).status_code, 200)
        usuario.is_staff = usuario.is_superuser = True
        usuario.save()
        self.assertRedirects(self.client.post(reverse("acceso"), datos), panel)
        lugar = Destino.objects.get(slug="playa-rincon")
        edicion = reverse("admin:guia_destino_change", args=[lugar.pk])
        campos = ("nombre", "slug", "provincia", "categoria", "resumen", "descripcion",
                  "plan", "imagen", "texto_foto", "fuente", "orden", "publicado", "portada")
        cambios = {campo: getattr(lugar, campo) for campo in campos}
        cambios["resumen"] = "Texto escrito desde la administración."
        self.assertEqual(self.client.post(edicion, cambios).status_code, 302)
        self.assertContains(self.client.get(lugar.get_absolute_url()), cambios["resumen"])


class ContactoTests(TestCase):
    datos = {"nombre": "Visitante de prueba", "correo": "visita@example.test",
             "asunto": "Consulta sobre un destino", "mensaje": "¿Qué lugares incluye la guía?"}

    @override_settings(MODO_CORREO="smtp", EMAIL_BACKEND="django.core.mail.backends.locmem.EmailBackend",
                       DEFAULT_FROM_EMAIL="sitio@example.test", CONTACTO_DESTINO="equipo@example.test")
    def test_envio_al_equipo_con_respuesta_al_visitante(self):
        respuesta = self.client.post(reverse("contacto"), self.datos, follow=True)
        self.assertContains(respuesta, "El servidor de correo aceptó")
        self.assertEqual(len(mail.outbox), 1)
        correo = mail.outbox[0]
        self.assertEqual(correo.to, ["equipo@example.test"])
        self.assertEqual(correo.reply_to, [self.datos["correo"]])
        self.assertIn(self.datos["mensaje"], correo.body)

    def test_correo_invalido_no_envia(self):
        with patch("guia.views.EmailMessage.send") as enviar:
            respuesta = self.client.post(reverse("contacto"), {**self.datos, "correo": "sin-arroba"})
        self.assertIn("correo", respuesta.context["form"].errors)
        enviar.assert_not_called()

    def test_fallo_de_transporte_conserva_el_mensaje(self):
        with patch("guia.views.EmailMessage.send", side_effect=SMTPException):
            with self.assertLogs("guia.views", level="WARNING"):
                respuesta = self.client.post(reverse("contacto"), self.datos)
        self.assertContains(respuesta, "El mensaje no se pudo enviar")
        self.assertContains(respuesta, self.datos["mensaje"])

    def test_buzon_de_clase_escribe_el_correo(self):
        with TemporaryDirectory() as carpeta, override_settings(
            MODO_CORREO="archivo", EMAIL_BACKEND="django.core.mail.backends.filebased.EmailBackend",
            EMAIL_FILE_PATH=carpeta, DEFAULT_FROM_EMAIL="sitio@example.test", CONTACTO_DESTINO="equipo@example.test",
        ):
            respuesta = self.client.post(reverse("contacto"), self.datos, follow=True)
            self.assertContains(respuesta, "buzón local de demostración")
            enviados = list(Path(carpeta).glob("*.log"))
            self.assertEqual(len(enviados), 1)
            self.assertIn("Reply-To: visita@example.test", enviados[0].read_text(encoding="utf-8"))
