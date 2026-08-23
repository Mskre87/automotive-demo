from django.urls import path

from .views import ContactView

app_name = "contact"

urlpatterns = [path("contacto/", ContactView.as_view(), name="contact")]
