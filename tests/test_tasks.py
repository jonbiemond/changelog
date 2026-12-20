"""Test background tasks."""

import pytest
from django.tasks import TaskResultStatus

from changelog.core import tasks
from changelog.core.models import Post
from tests.factories import PostFactory


@pytest.mark.django_db
def test_send_email_is_executed():
    """The task is executed and an email is sent."""
    post = PostFactory.create()
    result = tasks.send_post_modified_email.enqueue(verb="create", post_id=post.pk)
    assert result.status == TaskResultStatus.SUCCESSFUL
    assert result.is_finished
    assert result.return_value == 1


@pytest.mark.django_db
def test_send_email_for_missing_post(caplog):
    """The task logs the missing post and no email is sent."""
    result = tasks.send_post_modified_email.enqueue(verb="delete", post_id=0)
    assert result.status == TaskResultStatus.SUCCESSFUL
    assert result.is_finished
    assert result.return_value == 0
    assert "Email not sent, post with id '0' does not exist." in caplog.text


@pytest.mark.django_db
def test_delete_and_send_email():
    """The post is deleted and an email is sent."""
    post = PostFactory.create()
    result = tasks.delete_post_and_send_email.enqueue(post_id=post.pk)
    assert result.status == TaskResultStatus.SUCCESSFUL
    assert result.is_finished
    assert result.return_value == 1
    assert not Post.objects.filter(pk=1).exists()


@pytest.mark.django_db
def test_delete_and_send_email_for_missing_post():
    """The task does not send an email for a post that doesn't exist."""
    result = tasks.delete_post_and_send_email.enqueue(post_id=0)
    assert result.status == TaskResultStatus.SUCCESSFUL
    assert result.is_finished
    assert result.return_value == 0
