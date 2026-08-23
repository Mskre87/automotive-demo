import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="FAQ",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("is_active", models.BooleanField(default=True, verbose_name="Activo")),
                ("order", models.PositiveIntegerField(db_index=True, default=0, verbose_name="Orden")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("question", models.CharField(max_length=220, verbose_name="Pregunta")),
                ("answer", models.TextField(verbose_name="Respuesta")),
            ],
            options={"verbose_name": "pregunta frecuente", "verbose_name_plural": "preguntas frecuentes", "ordering": ["order", "question"]},
        ),
        migrations.CreateModel(
            name="Project",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("seo_title", models.CharField(blank=True, max_length=70, verbose_name="Título SEO")),
                ("seo_description", models.CharField(blank=True, max_length=160, verbose_name="Descripción SEO")),
                ("is_active", models.BooleanField(default=True, verbose_name="Activo")),
                ("order", models.PositiveIntegerField(db_index=True, default=0, verbose_name="Orden")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("title", models.CharField(max_length=160, verbose_name="Título")),
                ("slug", models.SlugField(max_length=180, unique=True)),
                ("summary", models.CharField(blank=True, max_length=260, verbose_name="Resumen")),
                ("description", models.TextField(blank=True, verbose_name="Descripción")),
                ("category", models.CharField(blank=True, max_length=100, verbose_name="Categoría")),
                ("image", models.ImageField(blank=True, upload_to="projects/", verbose_name="Imagen")),
                ("completed_on", models.DateField(blank=True, null=True, verbose_name="Fecha")),
                ("external_url", models.URLField(blank=True, verbose_name="URL externa")),
                ("featured", models.BooleanField(default=False, verbose_name="Destacado")),
            ],
            options={"verbose_name": "proyecto", "verbose_name_plural": "proyectos", "ordering": ["order", "-completed_on", "title"]},
        ),
        migrations.CreateModel(
            name="Service",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("seo_title", models.CharField(blank=True, max_length=70, verbose_name="Título SEO")),
                ("seo_description", models.CharField(blank=True, max_length=160, verbose_name="Descripción SEO")),
                ("is_active", models.BooleanField(default=True, verbose_name="Activo")),
                ("order", models.PositiveIntegerField(db_index=True, default=0, verbose_name="Orden")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("title", models.CharField(max_length=140, verbose_name="Título")),
                ("slug", models.SlugField(max_length=160, unique=True)),
                ("short_description", models.CharField(blank=True, max_length=240, verbose_name="Descripción corta")),
                ("description", models.TextField(blank=True, verbose_name="Descripción")),
                ("image", models.ImageField(blank=True, upload_to="services/", verbose_name="Imagen")),
                ("price_label", models.CharField(blank=True, max_length=80, verbose_name="Precio / etiqueta")),
                ("featured", models.BooleanField(default=False, verbose_name="Destacado")),
            ],
            options={"verbose_name": "servicio", "verbose_name_plural": "servicios", "ordering": ["order", "title"]},
        ),
        migrations.CreateModel(
            name="Testimonial",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("is_active", models.BooleanField(default=True, verbose_name="Activo")),
                ("order", models.PositiveIntegerField(db_index=True, default=0, verbose_name="Orden")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("name", models.CharField(max_length=120, verbose_name="Nombre")),
                ("role", models.CharField(blank=True, max_length=120, verbose_name="Cargo")),
                ("company", models.CharField(blank=True, max_length=120, verbose_name="Empresa")),
                ("text", models.TextField(verbose_name="Testimonio")),
                ("rating", models.PositiveSmallIntegerField(default=5, validators=[django.core.validators.MinValueValidator(1), django.core.validators.MaxValueValidator(5)], verbose_name="Valoración")),
                ("image", models.ImageField(blank=True, upload_to="testimonials/", verbose_name="Imagen")),
            ],
            options={"verbose_name": "testimonio", "verbose_name_plural": "testimonios", "ordering": ["order", "name"]},
        ),
    ]
