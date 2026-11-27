from django.db import migrations


ARTICULOS = [{'titulo': 'Tu primera travesía por One Piece',
  'categoria': 'guia',
  'resumen': 'Si vas a descubrir la historia por primera vez, comienza por el principio y '
             'disfruta cómo se forma la tripulación.',
  'cuerpo': 'La aventura comienza en East Blue, donde Luffy empieza a reunir compañeros. Más '
            'que correr hacia los arcos posteriores, vale la pena prestar atención a las '
            'promesas y motivaciones de cada personaje.\n'
            '\n'
            'Puedes explorar el manga o la adaptación animada. Elige el formato que prefieras '
            'y consulta las plataformas oficiales disponibles en tu país. Esta guía evita '
            'revelar desenlaces para que vivas el viaje a tu ritmo.',
  'imagen': 'img/east-blue.jpg'},
 {'titulo': 'Diez compañeros, muchos sueños',
  'categoria': 'personajes',
  'resumen': 'La tripulación funciona porque cada integrante aporta algo que los demás '
             'necesitan.',
  'cuerpo': 'Luffy no navega solo. Nami orienta la ruta; Sanji prepara la comida; Chopper '
            'cuida la salud del grupo. Sus funciones muestran cómo una aventura depende tanto '
            'del valor como de la cooperación.\n'
            '\n'
            'Además de sus habilidades, los compañeros comparten confianza. Sus objetivos '
            'personales dan profundidad al recorrido y hacen que cada nueva isla sea más que '
            'un destino.',
  'imagen': 'img/tripulacion.jpg'},
 {'titulo': 'El encanto de las islas imposibles',
  'categoria': 'mundo',
  'resumen': 'La imaginación transforma el viaje en una experiencia llena de lugares '
             'inesperados.',
  'cuerpo': 'One Piece utiliza el mar como un escenario abierto a la sorpresa. Los personajes '
            'encuentran sociedades, paisajes y desafíos que cambian de una isla a otra. '
            'Skypiea es uno de los ejemplos más reconocibles de esa libertad creativa.\n'
            '\n'
            'La exploración invita a mantener la curiosidad: cada lugar permite descubrir '
            'nuevas costumbres y plantear preguntas sobre la libertad, las promesas y la '
            'convivencia.',
  'imagen': 'img/skypiea.jpg'}]

def cargar_articulos(apps, schema_editor):
    articulo = apps.get_model('bitacora', 'Articulo')
    articulo.objects.using(schema_editor.connection.alias).bulk_create(
        [articulo(**datos) for datos in ARTICULOS]
    )


class Migration(migrations.Migration):
    dependencies = [('bitacora', '0001_initial')]
    operations = [migrations.RunPython(cargar_articulos)]
