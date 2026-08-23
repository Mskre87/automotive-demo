from django.contrib import admin

from .models import SiteSettings


@admin.register(SiteSettings)
class SiteSettingsAdmin(admin.ModelAdmin):
    fieldsets = (
        ("Identidad", {"fields": ("business_name", "short_name", "tagline", "site_description")}),
        ("Marca", {"fields": ("logo", "favicon", "default_og_image")}),
        ("Contacto", {"fields": ("contact_email", "phone", "whatsapp", "address", "maps_url", "opening_hours")}),
        ("Redes", {"fields": ("instagram", "facebook", "tiktok", "linkedin")}),
        ("Sitio", {"fields": ("footer_text", "analytics_id")}),
    )

    def has_add_permission(self, request):
        return not SiteSettings.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False
