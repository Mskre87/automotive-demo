from django.contrib import admin

from .models import FAQ, Project, Service, Testimonial


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ("title", "price_label", "featured", "is_active", "order")
    list_filter = ("featured", "is_active")
    search_fields = ("title", "short_description", "description")
    prepopulated_fields = {"slug": ("title",)}
    list_editable = ("is_active", "order")


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "completed_on", "featured", "is_active", "order")
    list_filter = ("category", "featured", "is_active")
    search_fields = ("title", "summary", "description")
    prepopulated_fields = {"slug": ("title",)}
    list_editable = ("is_active", "order")


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ("name", "company", "rating", "is_active", "order")
    list_filter = ("rating", "is_active")
    search_fields = ("name", "company", "text")
    list_editable = ("is_active", "order")


@admin.register(FAQ)
class FAQAdmin(admin.ModelAdmin):
    list_display = ("question", "is_active", "order")
    list_filter = ("is_active",)
    search_fields = ("question", "answer")
    list_editable = ("is_active", "order")
