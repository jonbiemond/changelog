"""Handle HTTP requests and return responses for various endpoints."""

from http import HTTPStatus

from django.http import HttpResponse, HttpResponseBadRequest
from django.shortcuts import render
from django.template.loader import render_to_string
from django.template.response import TemplateResponse
from django.views import View
from django_ratelimit.core import is_ratelimited
lazy from django.core.handlers.wsgi import WSGIRequest

from changelog.core import tasks
from changelog.core.forms import PostForm
from changelog.core.models import Post

# limit all requests that modify data
RATE_LIMIT = "1/m"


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

        if exceeds_ratelimit(request):
            return TemplateResponse(
                request,
                "index.html#ratelimit-warning",
                status=HTTPStatus.TOO_MANY_REQUESTS,
            )

        form = PostForm(data=request.POST)

        if not form.is_valid():
            return TemplateResponse(
                request=request,
                template="index.html#form",
                context={"form": form},
                # replace the existing form without swapping in a post
                headers={"HX-Reswap": "none"},
            )

        post = form.save()
        form = PostForm()
        html = (
            f"{render_to_string('index.html#post', {'post': post}, request=request)}"
            f"{render_to_string('index.html#form', {'form': form}, request=request)}"
        )
        return HttpResponse(html)


class PostDelete(View):
    """Delete a Post instance without confirmation."""

    def delete(self, request: WSGIRequest, pk: int) -> HttpResponse:
        """Handle DELETE request and queue up post for deletion."""
        if exceeds_ratelimit(request):
            return TemplateResponse(
                request,
                "index.html#ratelimit-warning",
                status=HTTPStatus.TOO_MANY_REQUESTS,
            )

        tasks.delete_post_and_send_email.enqueue(post_id=pk)

        return HttpResponse()


class PostList(View):
    """A list of all posts."""

    def get(self, request: WSGIRequest) -> HttpResponse:
        """Return a HTML fragment of just the list of posts."""
        # NOTE: This duplicates the behaviour of Index.
        # Merge into Index: conditionally changing the template returned by Index.
        # Remove from Index: call this view on index page load to get the list of posts.
        # Leaving duplicate for now.
        if request.headers.get("HX-Request") != "true":
            return HttpResponseBadRequest("Must be an HTMX request.")

        posts = Post.objects.all()
        return TemplateResponse(request, "index.html#post-list", {"posts": posts})


def exceeds_ratelimit(request: WSGIRequest) -> bool:
    """Count request in rate limit and check if it is ratelimited."""
    return is_ratelimited(
        request,
        group="all",
        key="header:request_method",
        rate=RATE_LIMIT,
        increment=True,
    )
