# Nuevo cliente

## 1. Duplicar y aislar
- Crear un repositorio nuevo desde este starter.
- No reutilizar `.env` de otro cliente.
- Crear credenciales de base de datos exclusivas.
- Definir responsable del repositorio y del despliegue.

## 2. Alcance antes de código
Registrar por escrito:
- páginas y secciones incluidas;
- contenido que entrega el cliente;
- funcionalidades incluidas y excluidas;
- número de revisiones;
- dominio/hosting;
- plazo condicionado a recepción de material;
- mantenimiento posterior.

## 3. Personalización
- Configurar `SiteSettings`.
- Cambiar paleta, tipografía y composición visual.
- Cargar contenido real.
- Eliminar componentes no usados.
- No conservar textos/fotos de demos.

## 4. Privacidad y formularios
- Definir qué datos se necesitan realmente.
- Evitar recopilar datos innecesarios.
- Sustituir el aviso de privacidad de ejemplo.
- Verificar destinatario de notificaciones.
- Definir conservación y eliminación de leads.

## 5. Calidad
```bash
ruff check .
python manage.py makemigrations --check --dry-run
pytest
python manage.py check
```

## 6. Publicación
Seguir `DEPLOYMENT.md` y ejecutar `python manage.py check --deploy --settings=config.settings.production`.
