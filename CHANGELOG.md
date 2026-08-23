# Changelog

## 1.0.4 — Crédito verificable de autoría
- El footer identifica la demo como diseñada y desarrollada por Dimitri Bachkatov.
- El nombre enlaza al portafolio oficial `bachkatov.dev` para facilitar la verificación de autoría.
- Se mantiene explícito que NOIR Automotive Studio es una demo ficticia y no representa un negocio real.

## 1.0.3 — Hero y Before/After responsive
- El watermark del hero pasa de estar incrustado en el SVG a HTML/CSS responsive para evitar recortes.
- El comparador mantiene ambas imágenes en el mismo encuadre y usa clipping en lugar de redimensionar la capa.
- La mitad izquierda representa “Antes” y la derecha “Después” de forma coherente con las etiquetas.
- Se eliminan textos internos de los SVG del comparador para evitar superposiciones visuales.

## 1.0.1 — Límites del formulario de cotización
- Límites de caracteres explícitos para nombre, email, teléfono y mensaje.
- Mensaje limitado a 1.000 caracteres también en validación Django/servidor.
- Contador visual de caracteres en el campo de mensaje.
- Tests para límites y rechazo de mensajes demasiado largos.

## 1.0.0 — Automotive Demo
- Demo comercial ficticia basada en Django Client Starter.
- Identidad NOIR Automotive Studio.
- Home orientado a conversión y responsive.
- Servicios, trabajos, testimonios y FAQ administrables.
- Nueva página de estudio.
- Before/after interactivo.
- Assets SVG originales incluidos localmente.
- Comando `seed_demo` para cargar contenido ficticio.
- SEO, sitemap, robots, formulario/leads y configuración de producción heredados del starter.

## Base
- Construido sobre el snapshot validado de `django-client-starter` recibido para esta demo.
