#!/usr/bin/env python
"""Entrada da integração Django preservada junto aos arquivos importados."""

import os
import sys

if __name__ == "__main__":
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "jogo_rank.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Não foi possível importar o Django. Certifique-se de que o Django está instalado corretamente."
        ) from exc
    execute_from_command_line(sys.argv)
