"""Background tasks to run outside the request-response cycle."""

import logging

from django.tasks import task

from changelog.core import mail
from changelog.core.models import Post

logger = logging.getLogger(__name__)


@task
def send_post_modified_email(verb: str, post_id: int) -> int:
    """
    Send a post modified message for a Post.

    Returning the number of successfully delivered messages (0 or 1).
    """
    try:
        post = Post.objects.get(pk=post_id)
    except Post.DoesNotExist:
        # exception traceback isn't really valuable here
        logger.error("Email not sent, post with id '%s' does not exist.", post_id)  # noqa: TRY400
        return 0
    return mail.post_modified_message(verb, post).send()


@task
def delete_post_and_send_email(post_id: int) -> int:
    """
    Delete a post and send a message.

    Returning the number of successfully delivered messages (0 or 1).
    """
    try:
        post = Post.objects.get(pk=post_id)
    except Post.DoesNotExist:
        return 0
    post.delete()
    return mail.post_modified_message("delete", post).send()
