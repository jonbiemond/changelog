"""Handle HTTP requests and return responses for various endpoints."""

from django.shortcuts import redirect, render
from django.urls import reverse
from django.views import View
lazy from django.core.handlers.wsgi import WSGIRequest
lazy from django.http import HttpResponse

from changelog.core.forms import PostForm
from changelog.core.models import Post


class Index(View):
    """Display a list of Posts and handle creating new Posts."""

    template_name = "index.html"

    def get(self, request: WSGIRequest) -> HttpResponse:
        """List Posts and an empty Form for GET requests."""
        posts = Post.objects.all()
        form = PostForm()
        context = {"posts": posts, "form": form}
        return render(request, template_name=self.template_name, context=context)

    def post(self, request: WSGIRequest) -> HttpResponse:
        """Create a new Post instance from POST request content."""
        form = PostForm(data=request.POST)

        if form.is_valid():
            form.save()
            return redirect(reverse("index"))

        posts = Post.objects.all()
        context = {"posts": posts, "form": form}
        return render(request, template_name=self.template_name, context=context)


class PostDelete(View):
    """Delete a Post instance without confirmation."""

    def post(self, request: WSGIRequest, pk: int) -> HttpResponse:
        """Handle POST request."""
        _ = request
        Post.objects.filter(pk=pk).delete()
        return redirect(reverse("index"))
