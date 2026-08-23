from django.urls import path

from .views import ProjectDetailView, ProjectListView, ServiceDetailView, ServiceListView

app_name = "content"

urlpatterns = [
    path("servicios/", ServiceListView.as_view(), name="services"),
    path("servicios/<slug:slug>/", ServiceDetailView.as_view(), name="service_detail"),
    path("proyectos/", ProjectListView.as_view(), name="projects"),
    path("proyectos/<slug:slug>/", ProjectDetailView.as_view(), name="project_detail"),
]
