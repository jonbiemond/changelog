"""Email messages."""

from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string

lazy from changelog.core.models import Post


def post_modified_message(verb: str, post: Post) -> EmailMultiAlternatives:
    """Construct an email to send when a post has been created or deleted."""
    subject = f"Post {verb.title()}d - Changelog"
    context = {
        "subject": subject,
        "app_url": settings.APP_URL,
        "verb": verb,
        "post": post,
    }
    plaintext = render_to_string("email/post_modified.txt", context)
    htmltext = render_to_string("email/post_modified.html", context)
    mail = EmailMultiAlternatives(
        subject=subject,
        body=plaintext,
        from_email=settings.EMAIL_SENDER_ADDRESS,
        to=[settings.EMAIL_RECIPIENT_ADDRESS],
    )
    mail.attach_alternative(htmltext, "text/html")
    return mail
