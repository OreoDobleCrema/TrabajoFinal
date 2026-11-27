from django.db import models
from django.templatetags.static import static
from django.urls import reverse
from django.utils.timezone import localdate


class Destino(models.Model):
    class Categoria(models.TextChoices):
        COSTA = "costa", "Costa"
        NATURALEZA = "naturaleza", "Naturaleza"
        CULTURA = "cultura", "Cultura"

    class Foto(models.TextChoices):
        RINCON = "rincon", "Playa Rincón"
        SALTO = "salto", "Salto de Jimenoa"
        COLONIAL = "colonial", "Ciudad Colonial"
        AGUA = "agua", "Bahía de las Águilas"
        DUNAS = "dunas", "Dunas de Baní"
        CHAVON = "chavon", "Altos de Chavón"

    nombre = models.CharField(max_length=100)
    slug = models.SlugField("dirección corta", max_length=110, unique=True)
    provincia = models.CharField("ubicación", max_length=90)
    categoria = models.CharField("categoría", max_length=16, choices=Categoria.choices)
    resumen = models.CharField("resumen", max_length=190)
    descripcion = models.TextField("descripción")
    plan = models.TextField("plan de visita", help_text="Escribe una recomendación por línea.")
    imagen = models.CharField("foto de la colección", max_length=15, choices=Foto.choices)
    foto_propia = models.ImageField("foto propia", upload_to="destinos/", blank=True,
                                    help_text="Si subes una foto, se mostrará en lugar de la de la colección.")
    texto_foto = models.CharField("descripción de la foto", max_length=175)
    fuente = models.URLField("fuente para ampliar", blank=True, max_length=350)
    portada = models.BooleanField("incluir en el carrusel", default=False)
    orden = models.PositiveSmallIntegerField("orden de aparición", default=10)
    publicado = models.BooleanField(default=True)

    class Meta:
        ordering = ["orden", "nombre"]

    def __str__(self):
        return self.nombre

    def get_absolute_url(self):
        return reverse("destino", args=[self.slug])

    @property
    def foto_url(self):
        if self.foto_propia:
            return self.foto_propia.url
        return static(f"guia/img/{self.imagen}.webp")

    @property
    def pasos(self):
        return [linea.strip() for linea in self.plan.splitlines() if linea.strip()]


class Articulo(models.Model):
    titulo = models.CharField("título", max_length=145)
    slug = models.SlugField("dirección corta", max_length=150, unique=True)
    resumen = models.CharField(max_length=210)
    cuerpo = models.TextField(help_text="Deja una línea en blanco entre párrafos.")
    destino = models.ForeignKey(Destino, on_delete=models.SET_NULL, null=True, blank=True,
                                related_name="articulos")
    fecha = models.DateField("fecha de publicación", default=localdate)
    publicado = models.BooleanField(default=True)

    class Meta:
        ordering = ["-fecha", "titulo"]
        verbose_name = "artículo"
        verbose_name_plural = "artículos"

    def __str__(self):
        return self.titulo

    def get_absolute_url(self):
        return reverse("articulo", args=[self.slug])
