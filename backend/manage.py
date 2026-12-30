#!/usr/bin/env python
"""Django's command-line utility."""

import os
import sys


def main() -> None:
    """Run administrative Django commands."""
    os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Django could not be imported. Ensure dependencies are installed with uv sync."
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
