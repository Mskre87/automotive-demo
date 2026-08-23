from django.http import HttpResponse
from django.views.generic import TemplateView

from apps.content.models import FAQ, Project, Service, Testimonial


class HomeView(TemplateView):
    template_name = "pages/home.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        services = Service.objects.filter(is_active=True)
        projects = Project.objects.filter(is_active=True)
        context.update(
            {
                "services": services.filter(featured=True)[:4] or services[:4],
                "projects": projects.filter(featured=True)[:6] or projects[:6],
                "testimonials": Testimonial.objects.filter(is_active=True)[:3],
                "faqs": FAQ.objects.filter(is_active=True)[:6],
            }
        )
        return context


class AboutView(TemplateView):
    template_name = "pages/about.html"


class PrivacyView(TemplateView):
    template_name = "pages/privacy.html"


def robots_txt(request):
    content = "User-agent: *\nAllow: /\nSitemap: {}\n".format(
        request.build_absolute_uri("/sitemap.xml")
    )
    return HttpResponse(content, content_type="text/plain")
