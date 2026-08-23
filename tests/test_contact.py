import pytest
from django.urls import reverse

from apps.contact.models import ContactSubmission


@pytest.mark.django_db
def test_valid_contact_is_saved(client):
    response = client.post(
        reverse("contact:contact"),
        {
            "name": "Cliente Demo",
            "email": "cliente@example.com",
            "phone": "",
            "message": "Necesito una página web.",
            "privacy_accepted": "on",
            "website": "",
        },
        follow=True,
    )
    assert response.status_code == 200
    assert ContactSubmission.objects.count() == 1


@pytest.mark.django_db
def test_contact_requires_email_or_phone(client):
    client.post(
        reverse("contact:contact"),
        {
            "name": "Cliente Demo",
            "email": "",
            "phone": "",
            "message": "Consulta",
            "privacy_accepted": "on",
            "website": "",
        },
    )
    assert ContactSubmission.objects.count() == 0


@pytest.mark.django_db
def test_honeypot_blocks_submission(client):
    client.post(
        reverse("contact:contact"),
        {
            "name": "Bot",
            "email": "bot@example.com",
            "phone": "",
            "message": "Spam",
            "privacy_accepted": "on",
            "website": "https://spam.example",
        },
    )
    assert ContactSubmission.objects.count() == 0


@pytest.mark.django_db
def test_contact_message_rejects_more_than_1000_characters(client):
    response = client.post(
        reverse("contact:contact"),
        {
            "name": "Cliente Demo",
            "email": "cliente@example.com",
            "phone": "",
            "message": "x" * 1001,
            "privacy_accepted": "on",
            "website": "",
        },
    )
    assert response.status_code == 200
    assert ContactSubmission.objects.count() == 0

    form = response.context["form"]
    assert "message" in form.errors
    assert any(
        error.code == "max_length"
        for error in form.errors.as_data()["message"]
    )


@pytest.mark.django_db
def test_contact_form_renders_character_limits(client):
    response = client.get(reverse("contact:contact"))
    content = response.content.decode()
    assert 'name="name"' in content and 'maxlength="120"' in content
    assert 'name="email"' in content and 'maxlength="254"' in content
    assert 'name="phone"' in content and 'maxlength="50"' in content
    assert 'name="message"' in content and 'maxlength="1000"' in content
