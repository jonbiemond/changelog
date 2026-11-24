"""Tests for the models of the core app."""

import pytest

from tests.factories import PostFactory


@pytest.mark.django_db
def test_post_factory():
    """The Post instance is instantiated with data."""
    post = PostFactory.create()
    assert post.message != ""
    assert post.created_at is not None
