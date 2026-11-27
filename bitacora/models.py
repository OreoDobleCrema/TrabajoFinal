from django.db import models


class Articulo(models.Model):
    CATEGORIAS = [
        ('guia', 'Guía para empezar'),
        ('personajes', 'Personajes'),
        ('mundo', 'El mundo'),
    ]
    IMAGENES = [
        ('img/east-blue.jpg', 'East Blue'),
        ('img/tripulacion.jpg', 'Tripulación'),
        ('img/skypiea.jpg', 'Skypiea'),
    ]
    titulo = models.CharField('título', max_length=150)
    categoria = models.CharField('categoría', max_length=16, choices=CATEGORIAS)
    resumen = models.TextField()
    cuerpo = models.TextField()
    imagen = models.CharField(max_length=40, choices=IMAGENES)

    class Meta:
        verbose_name = 'artículo'
        ordering = ['pk']

    def __str__(self):
        return self.titulo
