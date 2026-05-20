Tutorial 1
https://docs.djangoproject.com/es/6.0/intro/tutorial01/

# Django — Apps, vistas y URLs
---

# Idea base

En Django el flujo mínimo es sencillo:

```txt
request -> URL resolver -> view -> response
```

Pero lo importante no es saber que una URL llama a una view, sino entender dónde empieza a crecer mal un proyecto.

La primera decisión relevante es separar bien:

* configuración global del proyecto
* rutas principales
* apps por dominio o funcionalidad
* lógica de entrada
* lógica de negocio
* modelos y persistencia

Django permite hacerlo rápido y mal, o un poco más pensado desde el principio.

---

# Proyecto vs app

## Proyecto

El proyecto es el contenedor global.

No debería convertirse en un sitio donde meter lógica de negocio.

Normalmente debería encargarse de:

* settings
* URLs raíz
* configuración ASGI/WSGI
* conexión entre apps
* configuración global del sitio

Mentalmente:

```txt
El proyecto orquesta.
Las apps resuelven funcionalidades concretas.
```

## App

Una app debería representar una funcionalidad o dominio con sentido propio.

Ejemplos:

* `users`
* `billing`
* `orders`
* `polls`
* `api`

En proyectos reales conviene evitar crear apps por capas técnicas tipo:

```txt
views_app
models_app
forms_app
```

Eso suele escalar mal porque rompe la agrupación por dominio.

Mejor pensar:

```txt
¿Qué parte del negocio representa esta app?
```

---

# Crear una app

Siempre desde la carpeta donde está `manage.py`:

```bash
python manage.py startapp tutorial1
```

Esto crea una estructura inicial:

```txt
tutorial1/
    admin.py
    apps.py
    migrations/
    models.py
    tests.py
    views.py
```

Lectura útil de cada archivo:

* `views.py`: punto de entrada HTTP
* `models.py`: definición de entidades persistentes
* `admin.py`: exposición rápida en Django Admin
* `apps.py`: configuración de la app
* `tests.py`: tests iniciales, aunque en proyectos medianos suele quedarse pequeño
* `migrations/`: historial de cambios de base de datos

Puntualización práctica:

```txt
views.py no debería convertirse en el cajón desastre del proyecto.
```

Una view puede coordinar, validar entrada básica y devolver respuesta, pero si empieza a contener demasiada lógica de negocio probablemente toca extraer servicios, managers, use cases o funciones específicas según el estilo del proyecto.

---

# Primera view

Ejemplo mínimo:

```python
from django.http import HttpResponse


def index(request):
    return HttpResponse("Hola")
```

Esto demuestra el flujo básico, pero en una lectura más seria:

```txt
Una view es un adaptador entre HTTP y mi aplicación.
```

Recibe un request, interpreta la entrada, llama a la lógica correspondiente y devuelve una respuesta.

Cosas a vigilar cuando una view empieza a crecer:

* demasiados `if`
* queries mezcladas con lógica de negocio
* validaciones duplicadas
* lógica que sería difícil de testear sin levantar toda la request
* respuestas construidas de forma inconsistente

Señal de alerta:

```txt
Si para testear una regla de negocio necesito pasar siempre por la view, probablemente la lógica está demasiado acoplada.
```

---

# URLs de la app

Crear un `urls.py` dentro de la app:

```python
from django.urls import path
from .views import index

urlpatterns = [
    path("", index, name="index"),
]
```

Puntos importantes:

* `urlpatterns` define las rutas de esa app
* `path("", index)` significa que la raíz de esa app apunta a `index`
* `name="index"` permite referenciar esa URL sin hardcodearla

Esto último es importante.

Mejor usar nombres de URL que hardcodear rutas en templates, redirects o tests.

Ejemplo:

```python
reverse("index")
```

En proyectos reales, además, suele interesar usar `app_name`:

```python
app_name = "tutorial1"

urlpatterns = [
    path("", index, name="index"),
]
```

Así puedo referenciar:

```python
reverse("tutorial1:index")
```

Esto evita colisiones cuando varias apps tienen rutas llamadas igual, por ejemplo `index`, `detail`, `list`, etc.

---

# Import relativo en urls.py

Error típico:

```python
from views import index
```

Esto rompe porque Python intenta buscar un módulo global llamado `views`.

Lo correcto:

```python
from .views import index
```

El punto significa:

```txt
importa desde el paquete actual
```

Error real:

```txt
ModuleNotFoundError: No module named 'views'
```

Lectura productiva del error:

No es un error de Django como tal.
Es un error de imports de Python que Django encuentra al cargar el árbol de URLs.

Cuando Django arranca, valida las URLs.
Si una URL importa una view mal, el proyecto entero puede no levantar.

---

# Conectar la app al proyecto

En el `urls.py` principal:

```python
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("tutorial1/", include("tutorial1.urls")),
    path("admin/", admin.site.urls),
]
```

`include()` permite delegar parte del árbol de URLs a otra URLconf.

Mentalmente:

```txt
/tutorial1/ -> tutorial1.urls -> resto de rutas de la app
```

Esto permite que la app sea más portable.

Por ejemplo, si mañana quiero montar esa app bajo otra ruta:

```python
path("encuestas/", include("tutorial1.urls"))
```

La app no tendría por qué cambiar internamente.

Punto de criterio:

```txt
La app no debería depender demasiado de la ruta concreta donde se monta.
```

---

# Sobre la página inicial de Django

La página del cohete de Django aparece cuando todavía no he definido una URL propia para `/`.

No desaparece por crear una app.

Desaparece cuando empiezo a definir rutas propias o cuando una URL rota impide que el servidor arranque correctamente.

Punto importante:

```txt
Una URL rota puede romper el arranque aunque no esté entrando explícitamente en esa ruta desde el navegador.
```

Esto pasa porque Django carga y comprueba la configuración de URLs al arrancar.

---

# runserver

```bash
python manage.py runserver
```

Sirve para desarrollo local.

Cosas útiles:

* recarga automáticamente muchos cambios
* muestra errores rápido
* permite validar el flujo request/response
* no sirve como servidor de producción

Cosas a tener en cuenta:

* si creo archivos nuevos, a veces conviene reiniciar
* si toco imports o estructura de paquetes, reiniciar evita perder tiempo
* si el traceback parece enorme, normalmente el error útil está abajo

No normalizar:

```txt
“En mi runserver funciona” != “está listo para producción”
```

---

# Migraciones pendientes

Mensaje típico:

```txt
You have unapplied migrations
```

No es un error crítico al principio.

Significa que Django tiene migraciones pendientes para crear o actualizar tablas internas como:

* auth
* admin
* sessions
* contenttypes

Se aplica con:

```bash
python manage.py migrate
```

Punto profesional:

Las migraciones son parte del código del proyecto.
No son un detalle secundario.

Conviene revisarlas, entender qué cambian y no tratarlas como archivos mágicos que simplemente “aparecen”.

---

# Cosas que merece la pena evitar desde el principio

## 1. Views gordas

Una view demasiado grande suele ser síntoma de mala separación.

Evitar:

```txt
HTTP + validación + queries + reglas de negocio + formateo + side effects
```

todo mezclado en la misma función.

## 2. URLs gigantes

Si el `urls.py` principal empieza a crecer demasiado, probablemente hay apps que deberían tener su propio `urls.py`.

## 3. Imports circulares

Muy típicos cuando varias capas empiezan a llamarse entre sí sin criterio.

Ejemplo de olor:

```txt
views importa services
services importa views
```

## 4. Nombres genéricos

Evitar nombres como:

```txt
utils.py
helpers.py
common.py
stuff.py
```

No siempre están mal, pero suelen convertirse en cajones desastre.

Mejor nombres que expliquen intención.

## 5. Hardcodear rutas

Mejor usar nombres de URL y `reverse()` cuando tenga sentido.

## 6. Confundir estructura con arquitectura

Que Django cree archivos no significa que esa sea toda la arquitectura.

La estructura inicial es un punto de partida, no una obligación de meter todo ahí.

---

# Cosas que puedo ir observando mientras avanzo

Preguntas útiles al tocar Django:

* ¿Esta app representa un dominio real o solo la he creado por comodidad?
* ¿Esta view está coordinando o está haciendo demasiado?
* ¿Esta lógica se puede testear sin HTTP?
* ¿Esta URL tiene un nombre estable?
* ¿Estoy importando desde el sitio correcto?
* ¿Estoy acoplando la app a una ruta concreta?
* ¿Este archivo está creciendo porque toca o porque estoy metiendo cosas sin criterio?

---

# Resumen mental

```txt
Proyecto = configuración y orquestación.
App = funcionalidad/dominio.
URL = entrada.
View = adaptador HTTP.
Lógica = mejor separada si empieza a crecer.
Modelo = persistencia y reglas cercanas a datos.
```

La parte básica de Django es fácil.
Lo interesante es empezar pronto a leer la estructura con criterio para no construir deuda desde el tutorial.
