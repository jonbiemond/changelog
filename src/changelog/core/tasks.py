"""Background tasks to run outside the request-response cycle."""

from django.tasks import task

from changelog.core import mail
from changelog.core.models import Post


@task
def send_post_modified_email(verb: str, post_id: int) -> int:
    """
    Send a post modified message for a Post.

    Returning the number of successfully delivered messages (0 or 1).
    """
    post = Post.objects.get(pk=post_id)
    return mail.post_modified_message(verb, post).send()
