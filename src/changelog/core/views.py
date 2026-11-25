"""Handle HTTP requests and return responses for various endpoints."""

from django.shortcuts import render
lazy from django.core.handlers.wsgi import WSGIRequest
lazy from django.http import HttpResponse

from changelog.core.models import Post


def index(request: WSGIRequest) -> HttpResponse:
    """Handle requests for the home page."""
    posts = Post.objects.all()
    context = {"posts": posts}
    return render(request, template_name="index.html", context=context)
