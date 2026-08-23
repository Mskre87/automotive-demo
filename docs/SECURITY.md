# Seguridad

## Incluido
- secretos fuera del repositorio;
- `DEBUG=False` en producción;
- hosts y orígenes CSRF configurables;
- CSRF de Django;
- cookies seguras en producción;
- redirección HTTPS configurable;
- `X-Frame-Options: DENY`;
- `nosniff` y referrer policy;
- HSTS opt-in;
- validadores de contraseña de Django;
- formulario con honeypot y minimización de datos;
- Dependabot y CI.

## Antes de cada producción
- actualizar a la última versión parche de la rama soportada;
- revisar avisos de seguridad de dependencias;
- `python manage.py check --deploy`;
- comprobar HTTPS real;
- limitar acceso a PostgreSQL;
- ejecutar procesos con usuario sin privilegios;
- configurar backups y restauración;
- revisar permisos del Admin;
- proteger el servidor/reverse proxy;
- revisar logs sin exponer secretos/datos personales.

## No incluido por defecto
- WAF/CDN;
- rate limiting distribuido;
- MFA para Django Admin;
- CSP específica del proyecto;
- SSO;
- SIEM/Sentry;
- antivirus de uploads.

Añadirlos solo según el riesgo y alcance real. La ausencia en el starter no significa que nunca sean necesarios.
