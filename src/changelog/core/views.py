"""Handle HTTP requests and return responses for various endpoints."""

from django.http import HttpResponse
lazy from django.core.handlers.wsgi import WSGIRequest


def index(request: WSGIRequest) -> HttpResponse:
    """Handle requests for the home page."""
    _ = request
    return HttpResponse("Hola amigo!")
