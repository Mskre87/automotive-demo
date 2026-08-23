from django import forms

from .models import ContactSubmission


class ContactForm(forms.ModelForm):
    website = forms.CharField(required=False, widget=forms.HiddenInput)
    privacy_accepted = forms.BooleanField(
        required=True,
        label="Acepto el tratamiento de mis datos para responder esta solicitud.",
    )

    class Meta:
        model = ContactSubmission
        fields = ("name", "email", "phone", "message", "privacy_accepted")
        widgets = {
            "name": forms.TextInput(
                attrs={"autocomplete": "name", "maxlength": 120}
            ),
            "email": forms.EmailInput(
                attrs={"autocomplete": "email", "maxlength": 254}
            ),
            "phone": forms.TextInput(
                attrs={"autocomplete": "tel", "maxlength": 50}
            ),
            "message": forms.Textarea(
                attrs={
                    "rows": 5,
                    "maxlength": 1000,
                    "data-char-limit": 1000,
                }
            ),
        }

    def clean(self):
        cleaned = super().clean()
        if cleaned.get("website"):
            raise forms.ValidationError("No fue posible procesar el formulario.")
        if not cleaned.get("email") and not cleaned.get("phone"):
            raise forms.ValidationError("Ingresa un email o teléfono de contacto.")
        return cleaned
