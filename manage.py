#!/usr/bin/env python
"""Utilitário de linha de comando do Django (runserver, startapp, etc.)."""
import os
import sys


def main():
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "sistema.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Não foi possível importar o Django. Ele está instalado e a "
            "virtualenv está ativada?"
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
