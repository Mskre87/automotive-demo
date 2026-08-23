import pytest

from apps.core.models import SiteSettings


@pytest.mark.django_db
def test_site_settings_uses_singleton_primary_key():
    site = SiteSettings.objects.create(business_name="Demo")
    assert site.pk == 1


@pytest.mark.django_db
def test_site_settings_delete_is_disabled():
    site = SiteSettings.objects.create(business_name="Demo")
    site.delete()
    assert SiteSettings.objects.filter(pk=1).exists()
