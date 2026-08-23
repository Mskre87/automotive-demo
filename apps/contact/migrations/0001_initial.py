from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(
            name="ContactSubmission",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120, verbose_name="Nombre")),
                ("email", models.EmailField(blank=True, max_length=254, verbose_name="Email")),
                ("phone", models.CharField(blank=True, max_length=50, verbose_name="Teléfono")),
                ("message", models.TextField(verbose_name="Mensaje")),
                ("privacy_accepted", models.BooleanField(default=False, verbose_name="Aceptó privacidad")),
                ("source", models.CharField(blank=True, max_length=255, verbose_name="Origen")),
                ("is_read", models.BooleanField(default=False, verbose_name="Leído")),
                ("created_at", models.DateTimeField(auto_now_add=True, db_index=True)),
            ],
            options={"verbose_name": "contacto", "verbose_name_plural": "contactos", "ordering": ["-created_at"]},
        ),
    ]
