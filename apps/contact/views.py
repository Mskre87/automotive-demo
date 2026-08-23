import logging

from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.urls import reverse_lazy
from django.views.generic import FormView

from .forms import ContactForm

logger = logging.getLogger(__name__)


class ContactView(FormView):
    template_name = "pages/contact.html"
    form_class = ContactForm
    success_url = reverse_lazy("contact:contact")

    def form_valid(self, form):
        submission = form.save(commit=False)
        submission.source = self.request.META.get("HTTP_REFERER", "")[:255]
        submission.save()

        if settings.CONTACT_NOTIFICATION_EMAIL:
            try:
                send_mail(
                    subject=f"Nuevo contacto web: {submission.name}",
                    message=(
                        f"Nombre: {submission.name}\n"
                        f"Email: {submission.email or '-'}\n"
                        f"Teléfono: {submission.phone or '-'}\n\n"
                        f"Mensaje:\n{submission.message}"
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.CONTACT_NOTIFICATION_EMAIL],
                    fail_silently=False,
                )
            except Exception:
                logger.exception("El lead se guardó, pero falló la notificación por email.")

        messages.success(self.request, "Gracias. Tu mensaje fue enviado correctamente.")
        return super().form_valid(form)
