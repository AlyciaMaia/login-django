"""Configuração WSGI: aloca o Django no servidor web."""
import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "sistema.settings")

application = get_wsgi_application()
