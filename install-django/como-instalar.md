# Instalar Django

## Crear venv

```bash
python3 -m venv venv
```

## Activar venv

```bash
source venv/bin/activate
```

## Actualizar pip

```bash
pip install --upgrade pip
```

## Instalar Django

```bash
pip install django
```

## Verificar instalación

```bash
django-admin --version
```

## Crear proyecto

```bash
django-admin startproject config .
```

## Levantar servidor

```bash
python manage.py runserver
```

## Crear requirements

```bash
pip freeze > requirements.txt
```
