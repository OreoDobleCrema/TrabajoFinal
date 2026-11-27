import json
from pathlib import Path

from django.db import migrations


def cargar_coleccion(apps, schema_editor):
    datos = json.loads(Path(__file__).with_name("coleccion_inicial.json").read_text(encoding="utf-8"))
    destinos = apps.get_model("guia", "Destino").objects.using(schema_editor.connection.alias)
    articulos = apps.get_model("guia", "Articulo").objects.using(schema_editor.connection.alias)
    for ficha in datos["destinos"]:
        destinos.get_or_create(slug=ficha.pop("slug"), defaults=ficha)
    for nota in datos["articulos"]:
        nota["destino"] = destinos.get(slug=nota["destino"])
        articulos.get_or_create(slug=nota.pop("slug"), defaults=nota)


class Migration(migrations.Migration):
    dependencies = [("guia", "0001_initial")]
    operations = [migrations.RunPython(cargar_coleccion, migrations.RunPython.noop)]
