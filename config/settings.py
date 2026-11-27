import os
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured
from django.core.management.utils import get_random_secret_key
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")

DEBUG = os.getenv("DJANGO_DEBUG", "1") == "1"
SECRET_KEY = os.getenv("DJANGO_SECRET_KEY")
if not SECRET_KEY:
    if not DEBUG:
        raise ImproperlyConfigured("Define DJANGO_SECRET_KEY en el entorno de producción.")
    # El comando preparar_demo guarda una clave local para conservar las sesiones.
    SECRET_KEY = get_random_secret_key()
ALLOWED_HOSTS = os.getenv("DJANGO_ALLOWED_HOSTS", "localhost,127.0.0.1,[::1]").split(",")

INSTALLED_APPS = [
    "guia.apps.GuiaConfig",
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
]
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]
ROOT_URLCONF = "config.urls"
TEMPLATES = [{
    "BACKEND": "django.template.backends.django.DjangoTemplates",
    "DIRS": [],
    "APP_DIRS": True,
    "OPTIONS": {"context_processors": [
        "django.template.context_processors.request",
        "django.contrib.auth.context_processors.auth",
        "django.contrib.messages.context_processors.messages",
    ]},
}]
WSGI_APPLICATION = "config.wsgi.application"
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3"}}
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]
LANGUAGE_CODE = "es"
TIME_ZONE = "America/Santo_Domingo"
USE_I18N = True
USE_TZ = True
STATIC_URL = "/static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"
LOGIN_REDIRECT_URL = "admin:index"

MODO_CORREO = os.getenv("MODO_CORREO", "archivo").lower()
if MODO_CORREO == "archivo":
    EMAIL_BACKEND = "django.core.mail.backends.filebased.EmailBackend"
elif MODO_CORREO == "smtp":
    EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
else:
    raise ImproperlyConfigured("MODO_CORREO debe ser archivo o smtp.")
EMAIL_FILE_PATH = BASE_DIR / "buzon_demo"
EMAIL_HOST = os.getenv("EMAIL_HOST", "localhost")
EMAIL_PORT = int(os.getenv("EMAIL_PORT", "587"))
EMAIL_HOST_USER = os.getenv("EMAIL_HOST_USER", "")
EMAIL_HOST_PASSWORD = os.getenv("EMAIL_HOST_PASSWORD", "")
EMAIL_USE_TLS = os.getenv("EMAIL_USE_TLS", "1") == "1"
EMAIL_USE_SSL = os.getenv("EMAIL_USE_SSL", "0") == "1"
EMAIL_TIMEOUT = 10
DEFAULT_FROM_EMAIL = os.getenv("DEFAULT_FROM_EMAIL") or EMAIL_HOST_USER
CONTACTO_DESTINO = os.getenv("CONTACTO_DESTINO", "")
if MODO_CORREO == "archivo":
    DEFAULT_FROM_EMAIL = DEFAULT_FROM_EMAIL or "sitio@example.test"
    CONTACTO_DESTINO = CONTACTO_DESTINO or "equipo@example.test"
elif not (DEFAULT_FROM_EMAIL and CONTACTO_DESTINO) or (EMAIL_USE_TLS and EMAIL_USE_SSL):
    raise ImproperlyConfigured(
        "Configura DEFAULT_FROM_EMAIL y CONTACTO_DESTINO y selecciona como máximo uno de TLS o SSL."
    )

REDES = [
    ("X", "twitter-x", os.getenv("SOCIAL_X") or "https://x.com/"),
    ("Instagram", "instagram", os.getenv("SOCIAL_INSTAGRAM") or "https://www.instagram.com/"),
    ("Facebook", "facebook", os.getenv("SOCIAL_FACEBOOK") or "https://www.facebook.com/"),
    ("LinkedIn", "linkedin", os.getenv("SOCIAL_LINKEDIN") or "https://www.linkedin.com/"),
    ("GitHub", "github", os.getenv("SOCIAL_GITHUB") or "https://github.com/OreoDobleCrema/TrabajoFinal"),
]
