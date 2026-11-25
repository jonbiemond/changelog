"""Tests for the models of the core app."""

import pytest

from changelog.core.models import Post
from tests.factories import PostFactory


@pytest.mark.django_db
def test_post_factory():
    """The Post instance is instantiated with data."""
    post = PostFactory.create()
    assert post.message != ""
    assert post.created_at is not None


@pytest.mark.django_db
def test_post_queryset_order():
    """The Posts are ordered from newest to oldest."""
    post_1 = PostFactory.create()
    post_2 = PostFactory.create()
    assert Post.objects.first() == post_2
    assert Post.objects.last() == post_1
