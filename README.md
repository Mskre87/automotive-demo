# NOIR Automotive Studio — Django Demo

Demo comercial ficticia construida sobre `django-client-starter` para mostrar cómo puede verse un sitio premium de detailing/estética automotriz.

> **Importante:** NOIR Automotive Studio es una marca ficticia creada exclusivamente para demostración. Los testimonios, proyectos, precios y datos de contacto incluidos por el comando de seed también son ficticios.

## Qué demuestra

- Django 5.2 LTS + PostgreSQL.
- Diseño premium responsive y accesible.
- Home orientado a conversión.
- Servicios administrables.
- Proyectos/trabajos administrables.
- Testimonios y FAQ administrables.
- Formulario de contacto con persistencia de leads.
- Django Admin.
- SEO base, sitemap, robots y Open Graph.
- Before/after interactivo.
- Animaciones respetando `prefers-reduced-motion`.
- Configuración development/production y WhiteNoise en producción.
- Tests, Ruff, GitHub Actions y Dependabot heredados del starter.

## Puesta en marcha — Windows PowerShell

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
Copy-Item .env.example .env
```

Genera `DJANGO_SECRET_KEY`:

```powershell
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Crea PostgreSQL desde pgAdmin/psql:

```sql
CREATE USER automotive_demo WITH PASSWORD 'cambia-esta-password';
ALTER USER automotive_demo CREATEDB; -- solo desarrollo/testing local
CREATE DATABASE automotive_demo OWNER automotive_demo;
```

Configura `.env` y luego:

```powershell
python manage.py migrate
python manage.py seed_demo
python manage.py createsuperuser
python manage.py check
pytest
ruff check .
python manage.py runserver
```

Abre:

- Sitio: `http://127.0.0.1:8000/`
- Admin: `http://127.0.0.1:8000/admin/`

## Datos demo

`python manage.py seed_demo` crea contenido ficticio de demostración en PostgreSQL. Puedes ejecutarlo más de una vez: usa `update_or_create` y no duplica el contenido base.

## Estructura

La arquitectura genérica del starter se conserva. La identidad visual, templates y contenido pertenecen únicamente a esta demo.

## Producción

Esta demo no debe publicarse como si NOIR fuese un negocio real. Si se despliega públicamente como muestra comercial, debe indicarse claramente que se trata de una demostración ficticia y revisar `docs/DEPLOYMENT.md`, `docs/SECURITY.md` y `docs/SEO.md` antes de exponerla.
