"""Test background tasks."""

import pytest
from django.tasks import TaskResultStatus

from changelog.core import tasks
from tests.factories import PostFactory


@pytest.mark.django_db
def test_send_email_is_executed():
    """The task is executed and an email is sent."""
    post = PostFactory.create()
    result = tasks.send_post_modified_email.enqueue(verb="create", post_id=post.pk)
    assert result.status == TaskResultStatus.SUCCESSFUL
    assert result.is_finished
    assert result.return_value == 1
