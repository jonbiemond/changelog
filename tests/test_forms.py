"""Tests for the Forms."""

import pytest

from changelog.core.forms import PostForm


def test_expected_input_is_valid():
    """The PostForm is valid with the expected input."""
    data = {"message": "A new post."}
    form = PostForm(data=data)
    assert form.is_valid(), dict(form.errors)


def test_blank_message_is_not_valid():
    """The PostForm requires a message."""
    data = {"message": ""}
    form = PostForm(data=data)
    assert not form.is_valid()
    assert "message" in form.errors


@pytest.mark.django_db
def test_save_new_post_to_database():
    """A new Post instance is saved to the database."""
    data = {"message": "A new post."}
    form = PostForm(data=data)
    assert form.is_valid(), dict(form.errors)
    post = form.save()
    assert post.created_at is not None
