import secrets

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Crea la cuenta de administración local en el primer arranque.'

    def handle(self, *args, **options):
        usuarios = get_user_model().objects
        if usuarios.filter(username='equipo').exists():
            return
        clave = secrets.token_urlsafe(14)
        usuarios.create_superuser(username='equipo', password=clave)
        self.stdout.write(f'Acceso local: equipo | Contraseña: {clave}')
