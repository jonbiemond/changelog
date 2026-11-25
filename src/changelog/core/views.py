"""Handle HTTP requests and return responses for various endpoints."""

from django.shortcuts import redirect, render
from django.urls import reverse
from django.views.decorators.http import require_http_methods
lazy from django.core.handlers.wsgi import WSGIRequest
lazy from django.http import HttpResponse

from changelog.core.forms import PostForm
from changelog.core.models import Post


def index(request: WSGIRequest) -> HttpResponse:
    """Handle requests for the home page."""
    posts = Post.objects.all()
    form = PostForm()
    context = {"posts": posts, "form": form}
    template = "index.html"

    if request.POST:
        form = PostForm(data=request.POST)

        if not form.is_valid():
            context["form"] = form
            return render(request, template_name=template, context=context)

        form.save()
        return redirect(reverse("index"))

    return render(request, template_name=template, context=context)


@require_http_methods(["POST"])
def post_delete(request: WSGIRequest, pk: int) -> HttpResponse:
    """Delete a Post instance."""
    _ = request
    Post.objects.filter(pk=pk).delete()
    return redirect(reverse("index"))
