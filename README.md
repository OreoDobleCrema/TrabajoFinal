# Rumbo Quisqueya

**La isla, por descubrir.** Una guía de viajes dominicana hecha con Django, Python, SQLite, plantillas HTML, Bootstrap, CSS y JavaScript. Incluye seis destinos y tres artículos que el equipo puede editar durante la exposición.

## Abrir el proyecto

1. Instala Python 3.12 o utiliza una versión compatible con las dependencias. En Windows, verifica la instalación con `py --version`.
2. En GitHub, elige **Code → Download ZIP**, extrae la carpeta y ábrela en Visual Studio Code. También puedes clonar el repositorio.
3. Abre una terminal en la carpeta que contiene `manage.py` e `iniciar.py`. En Windows ejecuta:

   ```powershell
   py iniciar.py
   ```

   En macOS o Linux usa `python3 iniciar.py`. El primer arranque necesita internet para instalar dependencias. Las fotos, fuentes, estilos y scripts del sitio están incluidos.

4. Abre <http://127.0.0.1:8000/>. Selecciona **Acceso** e inicia sesión como **equipo** con la contraseña que aparece en la terminal la primera vez. Para detener el servidor, presiona **Ctrl+C**.

El iniciador crea un entorno virtual y ejecuta `preparar_demo`. Ese comando prepara SQLite, aplica las migraciones, guarda una clave local para las sesiones y crea el administrador. Los arranques siguientes conservan las ediciones y la contraseña. Si el grupo ya tiene la base de demostración preparada, puede colocarla junto a `manage.py` **antes del primer arranque** y utilizar su contraseña correspondiente.

### Comandos equivalentes en Windows

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe manage.py preparar_demo
.\.venv\Scripts\python.exe manage.py runserver
```

Para elegir una nueva contraseña local, ejecuta `.\.venv\Scripts\python.exe manage.py changepassword equipo`. En macOS y Linux, el intérprete del entorno se encuentra en `.venv/bin/python`.

## Recorrido por el sitio

| Página | Qué se puede mostrar |
| --- | --- |
| Inicio, `/` | Carrusel con controles y enlaces a destinos, catálogo y artículos. |
| Destinos, `/destinos/` | Catálogo consultado en SQLite y filtros por costa, naturaleza y cultura. |
| Ficha de destino | Imagen adaptable, descripción, lecturas relacionadas y plan de visita. **Ver mi plan** abre un modal. **Copiar plan** activa una alerta y copia la lista al portapapeles cuando el navegador lo permite. |
| Artículos, `/articulos/` | Listado y textos completos relacionados con los destinos. |
| Contacto, `/contacto/` | Formulario validado por Django, aviso de envío y enlaces con iconos a X, Instagram, Facebook, LinkedIn y GitHub. |
| Privacidad y créditos | Uso de datos y cookies, autores de las fotos y licencias. Ambas páginas están enlazadas en el pie. |
| Acceso, `/acceso/`, y panel, `/admin/` | Login con plantilla propia y administración de destinos y artículos. |

El logo del sol y las olas sirve también como favicon. Las páginas públicas comparten el encabezado y el pie con `extends` e `include`. La plantilla del administrador reutiliza los mismos componentes. Los enlaces y las tarjetas cambian de estilo al pasar el ratón. Cada página pública tiene título y descripción propios.

## Configurar el correo

**Para la exposición sin cuenta de correo**, el modo inicial `archivo` escribe los mensajes en archivos `.log` dentro de `buzon_demo/`. Después de enviar el formulario, abre el archivo más reciente en un editor para enseñar el asunto, destinatario, dirección de respuesta y cuerpo.

**Para recibir mensajes en una bandeja real**, abre el archivo local `.env` creado por el primer arranque, conserva su clave de Django y agrega los valores de tu proveedor. Sustituye los datos del ejemplo por los del equipo.

```dotenv
MODO_CORREO=smtp
EMAIL_HOST=smtp.example.com
EMAIL_PORT=587
EMAIL_USE_TLS=1
EMAIL_USE_SSL=0
EMAIL_HOST_USER=cuenta@example.com
EMAIL_HOST_PASSWORD=credencial-del-proveedor
DEFAULT_FROM_EMAIL=cuenta@example.com
CONTACTO_DESTINO=equipo@example.com
```

Reinicia el servidor y envía una consulta de prueba desde **Contacto**. El remitente debe estar autorizado por el proveedor. Si el proveedor exige TLS implícito, configura su puerto, habitualmente 465, con `EMAIL_USE_SSL=1` y `EMAIL_USE_TLS=0`. El correo del visitante va en `Reply-To` para que el equipo pueda responderle. Un fallo de conexión o autenticación muestra un aviso y conserva lo escrito.

Las variables opcionales `SOCIAL_X`, `SOCIAL_INSTAGRAM`, `SOCIAL_FACEBOOK` y `SOCIAL_LINKEDIN` permiten añadir los perfiles del grupo. Inicialmente apuntan a la página principal de cada red. El icono de GitHub abre este repositorio. Las opciones están reunidas en `.env.example`.

## Funcionamiento interno

| Archivo | Responsabilidad |
| --- | --- |
| `config/urls.py` y `guia/urls.py` | Asocian direcciones con vistas y conectan el panel de Django. |
| `guia/models.py` | Define `Destino` y `Articulo`. Una clave foránea permite asociar varios artículos a un destino. |
| `guia/views.py` | Consulta el ORM, filtra lo publicado, renderiza las plantillas y envía el formulario de contacto. |
| `guia/forms.py` | Valida los campos antes de crear el mensaje de correo. |
| `guia/admin.py` | Registra ambos modelos y configura los filtros y campos editables del panel. |
| `guia/templates/guia/` | Contiene la plantilla base, las páginas, los componentes compartidos y el login. |
| `guia/static/guia/` | Aloja las fotografías, el logo, los iconos, Bootstrap y los archivos propios `css/sitio.css` y `js/sitio.js`. |
| `guia/migrations/` | Crea las tablas y carga la colección inicial una vez. |

### Guion de exposición de seis minutos

1. **Inicio, un minuto.** Presenten el tema, cambien de diapositiva y abran la ficha del destino que aparece en la fotografía.
2. **Catálogo, un minuto.** Filtren por **Costa**, abran **Playa Rincón** y pulsen **Ver mi plan → Copiar plan**. Peguen el resultado en el Bloc de notas.
3. **Administración, dos minutos.** En otra pestaña entren por **Acceso → Destinos → Playa Rincón**. Cambien el resumen, guarden y actualicen la ficha que quedó abierta. Expliquen que el panel y la página consultan el mismo registro de SQLite.
4. **Código, un minuto.** Sigan una petición a `/destinos/` desde `guia/urls.py` hasta la función `destinos` en `views.py`. Muestren el filtro del modelo y el bucle `for` en `destinos.html` que presenta cada tarjeta.
5. **Contacto y cierre, un minuto.** Envíen un mensaje de prueba y muéstrenlo en el buzón correspondiente al modo elegido. Terminen enseñando un artículo y el enlace a la política de privacidad.

### Comprobaciones

Desde el entorno virtual, `python manage.py test` comprueba el catálogo, las páginas compartidas, el acceso al panel, la edición de un destino, el manejo de errores de correo y el buzón de clase. `python manage.py check` revisa la configuración de Django.

## Entrega en la plataforma

Un integrante entrega un archivo de texto con esta dirección del repositorio:

```text
https://github.com/OreoDobleCrema/TrabajoFinal
```

Las credenciales, los correos de prueba, las fotos cargadas desde el panel y la base local están excluidos del control de versiones.
