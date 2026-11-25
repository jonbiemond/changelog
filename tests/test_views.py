"""Integration tests asserting views return the expected response."""

from http import HTTPStatus

import pytest
from django.urls import reverse
from pytest_django.asserts import assertContains

from tests.factories import PostFactory


@pytest.mark.django_db
def test_get_response(client):
    """The response is okay and contains the expected content."""
    post = PostFactory.create()
    response = client.get(reverse("index"))
    assert response.status_code == HTTPStatus.OK
    assertContains(response, post.message)
