from django.urls import path

from .views import AboutView, HomeView, PrivacyView, robots_txt

app_name = "core"

urlpatterns = [
    path("", HomeView.as_view(), name="home"),
    path("estudio/", AboutView.as_view(), name="about"),
    path("privacidad/", PrivacyView.as_view(), name="privacy"),
    path("robots.txt", robots_txt, name="robots"),
]
