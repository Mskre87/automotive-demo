import pytest
from django.urls import reverse


@pytest.mark.django_db
def test_home_page(client):
    response = client.get(reverse("core:home"))
    assert response.status_code == 200


@pytest.mark.django_db
def test_about_page(client):
    response = client.get(reverse("core:about"))
    assert response.status_code == 200


@pytest.mark.django_db
def test_services_page(client):
    response = client.get(reverse("content:services"))
    assert response.status_code == 200


@pytest.mark.django_db
def test_projects_page(client):
    response = client.get(reverse("content:projects"))
    assert response.status_code == 200


@pytest.mark.django_db
def test_sitemap(client):
    response = client.get("/sitemap.xml")
    assert response.status_code == 200


@pytest.mark.django_db
def test_robots(client):
    response = client.get(reverse("core:robots"))
    assert response.status_code == 200
    assert "Sitemap:" in response.content.decode()
