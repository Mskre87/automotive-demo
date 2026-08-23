from urllib.parse import quote

from django.db import models


class SiteSettings(models.Model):
    business_name = models.CharField("Nombre del negocio", max_length=150, default="Mi negocio")
    short_name = models.CharField("Nombre corto", max_length=80, blank=True)
    tagline = models.CharField("Bajada / tagline", max_length=180, blank=True)
    site_description = models.CharField("Descripción SEO", max_length=160, blank=True)

    logo = models.ImageField("Logo", upload_to="core/branding/", blank=True)
    favicon = models.ImageField("Favicon", upload_to="core/branding/", blank=True)
    default_og_image = models.ImageField(
        "Imagen social por defecto", upload_to="core/branding/", blank=True
    )

    contact_email = models.EmailField("Email", blank=True)
    phone = models.CharField("Teléfono", max_length=50, blank=True)
    whatsapp = models.CharField("WhatsApp", max_length=50, blank=True)
    address = models.TextField("Dirección", blank=True)
    maps_url = models.URLField("URL de Google Maps", max_length=500, blank=True)
    opening_hours = models.TextField("Horario", blank=True)

    instagram = models.URLField(blank=True)
    facebook = models.URLField(blank=True)
    tiktok = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)

    footer_text = models.CharField("Texto del footer", max_length=255, blank=True)
    analytics_id = models.CharField("ID de analítica", max_length=100, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "configuración del sitio"
        verbose_name_plural = "configuración del sitio"

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    def delete(self, *args, **kwargs):
        return None

    @property
    def whatsapp_url(self):
        digits = "".join(char for char in self.whatsapp if char.isdigit())
        if not digits:
            return ""
        message = quote(f"Hola, quiero cotizar un servicio en {self.business_name}.")
        return f"https://wa.me/{digits}?text={message}"

    def __str__(self):
        return self.business_name
