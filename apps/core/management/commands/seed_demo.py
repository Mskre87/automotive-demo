from django.core.management.base import BaseCommand

from apps.content.models import FAQ, Project, Service, Testimonial
from apps.core.models import SiteSettings


class Command(BaseCommand):
    help = "Carga contenido ficticio para NOIR Automotive Studio."

    def handle(self, *args, **options):
        SiteSettings.objects.update_or_create(
            pk=1,
            defaults={
                "business_name": "NOIR Automotive Studio",
                "short_name": "NOIR",
                "tagline": "Detailing · Protection · Finish",
                "site_description": (
                    "Detailing, ceramic coating y protección automotriz premium. "
                    "Sitio de demostración desarrollado con Django."
                ),
                "contact_email": "studio@noir-demo.example",
                "phone": "+56 9 5555 0101",
                "whatsapp": "+56 9 5555 0101",
                "address": "Santiago, Chile — ubicación ficticia",
                "opening_hours": "Lunes a viernes 09:00–19:00\nSábado con reserva",
                "instagram": "https://www.instagram.com/",
                "footer_text": (
                    "Demo comercial ficticia de un estudio de detailing y protección automotriz."
                ),
            },
        )

        services = [
            {
                "slug": "paint-correction",
                "title": "Paint Correction",
                "short_description": "Corrección controlada de defectos, swirls y pérdida de claridad en la pintura.",
                "description": (
                    "Evaluamos el espesor y estado visual de la superficie antes de intervenir.\n\n"
                    "El proceso puede considerar una o más etapas de pulido según la condición de la pintura "
                    "y el nivel de corrección buscado. La prioridad es recuperar claridad y profundidad sin "
                    "prometer una eliminación irreal de todos los defectos.\n\n"
                    "La cotización definitiva se realiza después de inspeccionar el vehículo."
                ),
                "price_label": "Desde evaluación",
                "featured": True,
                "order": 1,
                "seo_title": "Paint Correction | NOIR Automotive Studio",
                "seo_description": "Corrección de pintura y recuperación de brillo mediante evaluación y proceso técnico.",
            },
            {
                "slug": "ceramic-coating",
                "title": "Ceramic Coating",
                "short_description": "Protección hidrofóbica y terminación profunda sobre una superficie correctamente preparada.",
                "description": (
                    "Un coating no reemplaza una buena preparación. Por eso la aplicación comienza con lavado, "
                    "descontaminación e inspección de la superficie.\n\n"
                    "Según el estado del vehículo puede recomendarse corrección previa. El objetivo es mejorar "
                    "facilidad de mantenimiento, comportamiento hidrofóbico y acabado visual."
                ),
                "price_label": "Cotización por vehículo",
                "featured": True,
                "order": 2,
                "seo_title": "Ceramic Coating | NOIR Automotive Studio",
                "seo_description": "Protección cerámica aplicada sobre superficies preparadas y revisadas técnicamente.",
            },
            {
                "slug": "ppf-front-protection",
                "title": "PPF Front Protection",
                "short_description": "Protección física para zonas expuestas a impacto, contaminación y uso cotidiano.",
                "description": (
                    "La instalación de PPF se plantea por paneles y zonas de exposición.\n\n"
                    "En esta demo el servicio se presenta como una funcionalidad comercial; un negocio real debe "
                    "definir materiales, garantías, cobertura y condiciones concretas antes de publicarlo."
                ),
                "price_label": "Según cobertura",
                "featured": True,
                "order": 3,
                "seo_title": "PPF | NOIR Automotive Studio",
                "seo_description": "Protección PPF por paneles y zonas de alta exposición.",
            },
            {
                "slug": "interior-detail",
                "title": "Interior Detail",
                "short_description": "Limpieza técnica de superficies, textiles y terminaciones interiores.",
                "description": (
                    "Un proceso pensado para recuperar limpieza y uniformidad sin saturar superficies con brillo "
                    "artificial.\n\nSe adapta a materiales, suciedad presente y condición general del habitáculo."
                ),
                "price_label": "Desde evaluación",
                "featured": True,
                "order": 4,
                "seo_title": "Interior Detail | NOIR Automotive Studio",
                "seo_description": "Detailing interior técnico para textiles, plásticos y superficies de cabina.",
            },
        ]
        for data in services:
            slug = data.pop("slug")
            Service.objects.update_or_create(slug=slug, defaults=data)

        projects = [
            {
                "slug": "m2-correction-coating",
                "title": "M2 · Correction & Coating",
                "summary": "Corrección en dos etapas y terminación cerámica sobre pintura de alto contraste.",
                "description": "Proyecto ficticio de demostración. Se plantea como caso visual para mostrar diagnóstico, corrección y protección final.\n\nEn un cliente real aquí podrían documentarse horas de trabajo, materiales, proceso, fotografías y recomendaciones posteriores.",
                "category": "Paint Correction",
                "featured": True,
                "order": 1,
                "seo_title": "M2 Correction & Coating | NOIR",
                "seo_description": "Caso demo de corrección de pintura y coating cerámico.",
            },
            {
                "slug": "x6-ceramic-protection",
                "title": "X6 · Ceramic Protection",
                "summary": "Preparación de superficie y protección orientada a uso diario y mantenimiento simple.",
                "description": "Caso ficticio creado para la demostración comercial de NOIR Automotive Studio. El contenido no describe un trabajo real realizado.",
                "category": "Ceramic Coating",
                "featured": True,
                "order": 2,
                "seo_title": "X6 Ceramic Protection | NOIR",
                "seo_description": "Caso demo de preparación y protección cerámica.",
            },
            {
                "slug": "rs3-gloss-restoration",
                "title": "RS3 · Gloss Restoration",
                "summary": "Recuperación de claridad y acabado con énfasis en profundidad visual.",
                "description": "Caso ficticio para mostrar cómo una web puede convertir trabajos del negocio en contenido de portafolio y prueba social.",
                "category": "Gloss Restoration",
                "featured": True,
                "order": 3,
                "seo_title": "RS3 Gloss Restoration | NOIR",
                "seo_description": "Caso demo de restauración de brillo automotriz.",
            },
            {
                "slug": "coupe-interior-reset",
                "title": "Coupé · Interior Reset",
                "summary": "Tratamiento interior centrado en limpieza, textura y terminación natural.",
                "description": "Proyecto ficticio de interior detailing creado únicamente para fines de demostración del sitio.",
                "category": "Interior Detail",
                "featured": True,
                "order": 4,
                "seo_title": "Interior Reset | NOIR",
                "seo_description": "Caso demo de detailing interior.",
            },
        ]
        for data in projects:
            slug = data.pop("slug")
            Project.objects.update_or_create(slug=slug, defaults=data)

        testimonials = [
            ("Cliente Demo 01", "La presentación del proceso fue clara y el resultado visual quedó exactamente en el estándar que buscábamos."),
            ("Cliente Demo 02", "Poder ver trabajos, servicios y contactar desde el celular hace que la experiencia se sienta mucho más profesional."),
            ("Cliente Demo 03", "El sitio transmite el nivel del servicio antes de enviar el primer mensaje. Eso cambia la conversación."),
        ]
        for index, (name, text) in enumerate(testimonials, start=1):
            Testimonial.objects.update_or_create(
                name=name,
                defaults={
                    "role": "Testimonio ficticio",
                    "company": "Demo",
                    "text": text,
                    "rating": 5,
                    "order": index,
                    "is_active": True,
                },
            )

        faqs = [
            ("¿Necesito una evaluación antes de cotizar?", "Para trabajos de corrección y protección, una revisión del estado permite definir un alcance y precio responsable."),
            ("¿Cuánto demora un servicio?", "Depende del tamaño del vehículo, condición y tratamiento. El plazo debe confirmarse al cotizar."),
            ("¿Puedo reservar por WhatsApp?", "Sí. La demo incluye un CTA directo a WhatsApp y un formulario que almacena leads en Django Admin."),
            ("¿El coating evita rayas?", "No debe presentarse como una protección absoluta contra rayas. Su función y limitaciones deben explicarse con claridad al cliente."),
            ("¿Los trabajos de esta web son reales?", "No. NOIR Automotive Studio es una marca ficticia y todos los casos de esta demo son ilustrativos."),
        ]
        for index, (question, answer) in enumerate(faqs, start=1):
            FAQ.objects.update_or_create(
                question=question,
                defaults={"answer": answer, "order": index, "is_active": True},
            )

        self.stdout.write(self.style.SUCCESS("Contenido demo NOIR cargado correctamente."))
