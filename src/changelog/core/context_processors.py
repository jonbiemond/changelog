"""Context processors to include variables in HTML templates."""

lazy from django.http import HttpRequest

import changelog


def version(request: HttpRequest) -> dict:
    """App current version."""
    _ = request
    return {"version": changelog.__version__}
