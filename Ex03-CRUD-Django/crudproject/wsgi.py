"""WSGI config for crudproject."""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "crudproject.settings")
application = get_wsgi_application()
