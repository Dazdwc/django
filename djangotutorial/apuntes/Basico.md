# Estructura inicial de mi proyecto Django

```txt
djangotutorial/
    manage.py
    mysite/
        __init__.py
        settings.py
        urls.py
        asgi.py
        wsgi.py
```

## manage.py

Es el script principal para interactuar con Django desde terminal.

Algunos comandos comunes son:

```bash
python manage.py runserver
python manage.py migrate
python manage.py createsuperuser
python manage.py startapp
```

Lo veo como el “control central” del proyecto.

---

## mysite/

Carpeta principal del proyecto.

Es el paquete Python del proyecto y contiene toda la configuración global.

Aquí no debería meter lógica de negocio directamente, sino configuración general y conexiones principales.

---

## settings.py

Configuración global del proyecto.

Aquí definiré cosas como:

* Apps instaladas
* Base de datos
* Idioma
* Zona horaria
* Archivos estáticos
* Middleware
* Templates
* Variables de entorno
* Configuración de seguridad

Seguramente acabaré entrando aquí constantemente.

---

## urls.py

Aquí definiré las URLs del proyecto.

Es básicamente el enrutador principal.

Aquí enlazaré URLs con vistas.

* Qué URL existe
* Qué vista ejecuta
* Qué app maneja esa ruta

Ejemplo mental:

```txt
/usuarios -> vista de usuarios
/admin -> panel de administración
/api -> endpoints API
```

Más adelante seguramente cada app tendrá su propio `urls.py` y este archivo principal simplemente conectará todos.

---

## asgi.py

Punto de entrada para servidores ASGI.

Se usa para cosas modernas como:

* WebSockets
* Tiempo real
* Async
* Channels

Al empezar seguramente ni lo tocaré.

---

## wsgi.py

Punto de entrada para servidores WSGI.

Se usa cuando despliegas Django en producción con servidores clásicos como:

* Gunicorn
* uWSGI

Tampoco creo que lo toque mucho al empezar.

---

# Flujo mental importante

Al principio Django parece bastante mágico, pero realmente el flujo suele ser:

```txt
URL -> Vista -> Lógica -> Base de datos -> Respuesta
```

La idea es entender poco a poco cómo encaja cada archivo dentro de este flujo.
