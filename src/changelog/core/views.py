"""Handle HTTP requests and return responses for various endpoints."""

from django.http import HttpResponse, HttpResponseBadRequest
from django.shortcuts import render
from django.template.loader import render_to_string
from django.views import View
lazy from django.core.handlers.wsgi import WSGIRequest

from changelog.core.forms import PostForm
from changelog.core.models import Post


class Index(View):
    """Display a list of Posts and handle creating new Posts."""

    def get(self, request: WSGIRequest) -> HttpResponse:
        """List Posts and an empty Form for GET requests."""
        posts = Post.objects.all()
        form = PostForm()
        context = {"posts": posts, "form": form}
        return render(request, template_name="index.html", context=context)

    def post(self, request: WSGIRequest) -> HttpResponse:
        """Create a new Post instance from POST request content."""
        if request.headers.get("HX-Request") != "true":
            return HttpResponseBadRequest("Must be an HTMX request.")

        form = PostForm(data=request.POST)

        if not form.is_valid():
            html = render_to_string("index.html#form", {"form": form}, request=request)
            return HttpResponse(html, headers={"HX-Reswap": "none"})

        post = form.save()
        form = PostForm()
        html = "".join(
            [
                render_to_string("index.html#post", {"post": post}, request=request),
                render_to_string("index.html#form", {"form": form}, request=request),
            ]
        )
        return HttpResponse(html)


class PostDelete(View):
    """Delete a Post instance without confirmation."""

    def delete(self, request: WSGIRequest, pk: int) -> HttpResponse:
        """Handle DELETE request."""
        _ = request
        Post.objects.filter(pk=pk).delete()
        return HttpResponse()
