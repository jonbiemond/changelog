"""Integration tests asserting views return the expected response."""

from http import HTTPStatus

import pytest
from django.urls import reverse
from pytest_django.asserts import assertContains


def test_index_get_response(client):
    """The response is okay and contains the expected content."""
    response = client.get(reverse("index"))
    assert response.status_code == HTTPStatus.OK
    assertContains(response, "Hola amigo!")
