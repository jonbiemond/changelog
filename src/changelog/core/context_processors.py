"""Context processors to include variables in HTML templates."""

lazy from django.http import HttpRequest

import changelog


def version(request: HttpRequest) -> dict:  # noqa: ARG001
    """App current version."""
    return {"version": changelog.__version__}
