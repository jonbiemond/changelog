"""Test context processors modify context as expected."""

import re

import pytest


@pytest.mark.django_db
def test_version_is_in_context(client):
    """App version is included in the request context."""
    response = client.get("/")
    assert re.search(r"\d+\.\d+\.\d+", response.context["version"])
