from django.db import models


class ContactSubmission(models.Model):
    name = models.CharField("Nombre", max_length=120)
    email = models.EmailField("Email", blank=True)
    phone = models.CharField("Teléfono", max_length=50, blank=True)
    message = models.TextField("Mensaje", max_length=1000)
    privacy_accepted = models.BooleanField("Aceptó privacidad", default=False)
    source = models.CharField("Origen", max_length=255, blank=True)
    is_read = models.BooleanField("Leído", default=False)
    created_at = models.DateTimeField(auto_now_add=True, db_index=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "contacto"
        verbose_name_plural = "contactos"

    def __str__(self):
        return f"{self.name} — {self.created_at:%Y-%m-%d %H:%M}"
