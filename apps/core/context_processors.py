from django.db import OperationalError, ProgrammingError

from .models import SiteSettings


def site_settings(request):
    try:
        site = SiteSettings.objects.first()
    except (OperationalError, ProgrammingError):
        site = None
    return {"site": site}
