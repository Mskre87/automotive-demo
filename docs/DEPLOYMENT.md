# Deployment

La infraestructura exacta depende del cliente. Esta base funciona bien con una arquitectura sencilla como Nginx/reverse proxy → Gunicorn → Django → PostgreSQL.

## Variables mínimas de producción

```env
DJANGO_SECRET_KEY=<secreto único>
DJANGO_ALLOWED_HOSTS=example.cl,www.example.cl
DJANGO_CSRF_TRUSTED_ORIGINS=https://example.cl,https://www.example.cl
DATABASE_URL=postgresql://USER:PASSWORD@HOST:5432/DB
DJANGO_SECURE_SSL_REDIRECT=True
DJANGO_BEHIND_PROXY=True
```

## Secuencia típica

```bash
pip install -r requirements.txt
python manage.py migrate --settings=config.settings.production
python manage.py collectstatic --noinput --settings=config.settings.production
python manage.py check --deploy --settings=config.settings.production
gunicorn config.wsgi:application
```

## HSTS

El starter deja `DJANGO_SECURE_HSTS_SECONDS=0` deliberadamente. Actívalo solo cuando HTTPS funcione correctamente y entiendas el impacto sobre el dominio/subdominios. No actives `preload` por copiar una configuración.

## Archivos media

WhiteNoise sirve estáticos, no debe utilizarse como solución de almacenamiento persistente de archivos subidos por usuarios en plataformas con filesystem efímero. Para esos despliegues configura almacenamiento persistente/objeto antes de usar imágenes cargadas desde Admin.

## Backups

Define y prueba:
- backup de PostgreSQL;
- backup de media;
- restauración;
- retención;
- responsable.
