from django.views.generic import DetailView, ListView

from .models import Project, Service


class ServiceListView(ListView):
    model = Service
    template_name = "pages/services.html"
    context_object_name = "services"

    def get_queryset(self):
        return Service.objects.filter(is_active=True)


class ServiceDetailView(DetailView):
    model = Service
    template_name = "pages/service_detail.html"
    context_object_name = "service"

    def get_queryset(self):
        return Service.objects.filter(is_active=True)


class ProjectListView(ListView):
    model = Project
    template_name = "pages/projects.html"
    context_object_name = "projects"

    def get_queryset(self):
        return Project.objects.filter(is_active=True)


class ProjectDetailView(DetailView):
    model = Project
    template_name = "pages/project_detail.html"
    context_object_name = "project"

    def get_queryset(self):
        return Project.objects.filter(is_active=True)
