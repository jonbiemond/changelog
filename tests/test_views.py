"""Integration tests asserting views return the expected response."""

from http import HTTPStatus

import pytest
from django.urls import reverse
from pytest_django.asserts import assertContains

from changelog.core.models import Post
from tests.factories import PostFactory


@pytest.mark.django_db
def test_get_response(client):
    """The response is okay and contains the expected content."""
    post = PostFactory.create()
    response = client.get(reverse("index"))
    assert response.status_code == HTTPStatus.OK
    assertContains(response, "form")
    assertContains(response, post.message)


@pytest.mark.django_db
def test_create_new_post(client):
    """The response redirects and creates a new Post instance."""
    data = {"message": "A new post."}
    response = client.post(reverse("index"), data=data)
    assert response.status_code == HTTPStatus.FOUND
    assert response.url == reverse("index")
    assert Post.objects.count() == 1


@pytest.mark.django_db
def test_post_invalid_data(client):
    """The response is okay and no Post is created."""
    data = {"message": ""}
    response = client.post(reverse("index"), data=data)
    assert response.status_code == HTTPStatus.OK
    assert Post.objects.count() == 0
