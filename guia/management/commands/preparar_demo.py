import os
import secrets

from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management import BaseCommand, CommandError, call_command
from dotenv import set_key


class Command(BaseCommand):
    help = "Prepara SQLite y el administrador equipo para la exposición local."

    def handle(self, *args, **options):
        if not settings.DEBUG:
            raise CommandError("Para preparar esta demostración local, activa DJANGO_DEBUG=1.")
        if not os.getenv("DJANGO_SECRET_KEY"):
            set_key(str(settings.BASE_DIR / ".env"), "DJANGO_SECRET_KEY", settings.SECRET_KEY)
        call_command("migrate", interactive=False, verbosity=options["verbosity"])
        usuarios = get_user_model().objects
        existente = usuarios.filter(username="equipo").first()
        if existente:
            if not (existente.is_active and existente.is_staff and existente.is_superuser):
                raise CommandError("El usuario equipo ya existe sin privilegios de administrador activo.")
            self.stdout.write("El administrador equipo ya existe y conserva su contraseña.")
            return
        clave = secrets.token_urlsafe(15)
        usuarios.create_superuser(username="equipo", email="", password=clave)
        self.stdout.write(self.style.SUCCESS(f"Administrador creado: equipo\nContraseña local: {clave}"))
        self.stdout.write("Guarda la contraseña para entrar en /acceso/.")
