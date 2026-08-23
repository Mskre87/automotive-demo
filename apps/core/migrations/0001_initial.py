from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="SiteSettings",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("business_name", models.CharField(default="Mi negocio", max_length=150, verbose_name="Nombre del negocio")),
                ("short_name", models.CharField(blank=True, max_length=80, verbose_name="Nombre corto")),
                ("tagline", models.CharField(blank=True, max_length=180, verbose_name="Bajada / tagline")),
                ("site_description", models.CharField(blank=True, max_length=160, verbose_name="Descripción SEO")),
                ("logo", models.ImageField(blank=True, upload_to="core/branding/", verbose_name="Logo")),
                ("favicon", models.ImageField(blank=True, upload_to="core/branding/", verbose_name="Favicon")),
                ("default_og_image", models.ImageField(blank=True, upload_to="core/branding/", verbose_name="Imagen social por defecto")),
                ("contact_email", models.EmailField(blank=True, max_length=254, verbose_name="Email")),
                ("phone", models.CharField(blank=True, max_length=50, verbose_name="Teléfono")),
                ("whatsapp", models.CharField(blank=True, max_length=50, verbose_name="WhatsApp")),
                ("address", models.TextField(blank=True, verbose_name="Dirección")),
                ("maps_url", models.URLField(blank=True, max_length=500, verbose_name="URL de Google Maps")),
                ("opening_hours", models.TextField(blank=True, verbose_name="Horario")),
                ("instagram", models.URLField(blank=True)),
                ("facebook", models.URLField(blank=True)),
                ("tiktok", models.URLField(blank=True)),
                ("linkedin", models.URLField(blank=True)),
                ("footer_text", models.CharField(blank=True, max_length=255, verbose_name="Texto del footer")),
                ("analytics_id", models.CharField(blank=True, max_length=100, verbose_name="ID de analítica")),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={"verbose_name": "configuración del sitio", "verbose_name_plural": "configuración del sitio"},
        ),
    ]
