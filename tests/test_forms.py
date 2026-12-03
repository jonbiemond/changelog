"""Tests for the Forms."""

import pytest

from changelog.core.forms import PostForm
from tests.factories import PostFactory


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


@pytest.mark.django_db
def test_new_post_commit_triggers_an_email(
    mailoutbox, django_capture_on_commit_callbacks
):
    """An email is sent when a new Post is saved and the transaction commits."""
    data = {"message": "A new post."}
    form = PostForm(data=data)
    assert form.is_valid(), dict(form.errors)
    with django_capture_on_commit_callbacks(execute=True):
        post = form.save()
    assert len(mailoutbox) == 1
    email = mailoutbox[0]
    assert email.subject == "Post Created - Changelog"
    assert email.body_contains(post.message)


@pytest.mark.django_db
def test_save_existing_post_does_not_send_an_email(
    mailoutbox, django_capture_on_commit_callbacks
):
    """The form does not send an email for an existing Post instance."""
    post = PostFactory.create()
    data = {"message": "An edited post."}
    form = PostForm(data=data, instance=post)
    assert form.is_valid(), dict(form.errors)
    with django_capture_on_commit_callbacks(execute=True):
        form.save()
    assert len(mailoutbox) == 0
