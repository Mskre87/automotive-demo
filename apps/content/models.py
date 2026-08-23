from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from django.urls import reverse


class OrderedActiveModel(models.Model):
    is_active = models.BooleanField("Activo", default=True)
    order = models.PositiveIntegerField("Orden", default=0, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True


class SEOModel(models.Model):
    seo_title = models.CharField("Título SEO", max_length=70, blank=True)
    seo_description = models.CharField("Descripción SEO", max_length=160, blank=True)

    class Meta:
        abstract = True


class Service(SEOModel, OrderedActiveModel):
    title = models.CharField("Título", max_length=140)
    slug = models.SlugField(unique=True, max_length=160)
    short_description = models.CharField("Descripción corta", max_length=240, blank=True)
    description = models.TextField("Descripción", blank=True)
    image = models.ImageField("Imagen", upload_to="services/", blank=True)
    price_label = models.CharField("Precio / etiqueta", max_length=80, blank=True)
    featured = models.BooleanField("Destacado", default=False)

    class Meta:
        ordering = ["order", "title"]
        verbose_name = "servicio"
        verbose_name_plural = "servicios"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("content:service_detail", kwargs={"slug": self.slug})


class Project(SEOModel, OrderedActiveModel):
    title = models.CharField("Título", max_length=160)
    slug = models.SlugField(unique=True, max_length=180)
    summary = models.CharField("Resumen", max_length=260, blank=True)
    description = models.TextField("Descripción", blank=True)
    category = models.CharField("Categoría", max_length=100, blank=True)
    image = models.ImageField("Imagen", upload_to="projects/", blank=True)
    completed_on = models.DateField("Fecha", null=True, blank=True)
    external_url = models.URLField("URL externa", blank=True)
    featured = models.BooleanField("Destacado", default=False)

    class Meta:
        ordering = ["order", "-completed_on", "title"]
        verbose_name = "proyecto"
        verbose_name_plural = "proyectos"

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("content:project_detail", kwargs={"slug": self.slug})


class Testimonial(OrderedActiveModel):
    name = models.CharField("Nombre", max_length=120)
    role = models.CharField("Cargo", max_length=120, blank=True)
    company = models.CharField("Empresa", max_length=120, blank=True)
    text = models.TextField("Testimonio")
    rating = models.PositiveSmallIntegerField(
        "Valoración",
        default=5,
        validators=[MinValueValidator(1), MaxValueValidator(5)],
    )
    image = models.ImageField("Imagen", upload_to="testimonials/", blank=True)

    class Meta:
        ordering = ["order", "name"]
        verbose_name = "testimonio"
        verbose_name_plural = "testimonios"

    def __str__(self):
        return self.name


class FAQ(OrderedActiveModel):
    question = models.CharField("Pregunta", max_length=220)
    answer = models.TextField("Respuesta")

    class Meta:
        ordering = ["order", "question"]
        verbose_name = "pregunta frecuente"
        verbose_name_plural = "preguntas frecuentes"

    def __str__(self):
        return self.question
