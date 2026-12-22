"""Test email message templates."""

import datetime as dt
import os
import zoneinfo
from zoneinfo import ZoneInfo

import pytest
from django.core.mail import EmailAlternative
from django.utils import timezone
from pytest_django.asserts import assertInHTML

from changelog.core.mail import post_modified_message
from tests.factories import PostFactory

utc_tz = ZoneInfo("UTC")


@pytest.mark.parametrize("verb", ["create", "delete"])
def test_subject_includes_verb(verb):
    """The email subject includes the action taken."""
    mail = post_modified_message(verb=verb, post=PostFactory.build())
    assert f"{verb.title()}d" in mail.subject


@pytest.mark.parametrize("verb", ["create", "delete"])
def test_body_includes_verb(verb):
    """The email body includes the action taken."""
    mail = post_modified_message(verb=verb, post=PostFactory.build())
    assert mail.body_contains(f"{verb}d")


def test_body_includes_link(settings):
    """The email body includes a link to the app."""
    settings.APP_URL = "https://changelog.com"
    mail = post_modified_message(verb="create", post=PostFactory.build())
    assert mail.body_contains(settings.APP_URL)


def test_body_includes_post_message():
    """The email body includes the post message."""
    post = PostFactory.build()
    mail = post_modified_message(verb="create", post=post)
    assert mail.body_contains(post.message)


def test_body_includes_post_timestamp():
    """The email body includes when the post was created."""
    post = PostFactory.build(created_at=dt.datetime(2026, 11, 25, 8, tzinfo=utc_tz))
    mail = post_modified_message(verb="create", post=post)
    assert mail.body_contains("Nov. 25, 2026, 8 a.m.")


@pytest.mark.skipif(
    os.getenv("MUTANT_UNDER_TEST") is not None, reason="Fails in mutmut."
)
def test_timestamp_in_body_is_always_in_utc():
    """The email body includes when the post was created."""
    post = PostFactory.build(created_at=dt.datetime(2026, 11, 25, 8, tzinfo=utc_tz))
    timezone.activate(zoneinfo.ZoneInfo("Europe/Paris"))
    mail = post_modified_message(verb="create", post=post)
    assert mail.body_contains("Nov. 25, 2026, 8 a.m."), mail.body


def test_html_message_exists():
    """The email is multipart, and includes the message in HTML."""
    post = PostFactory.build()
    mail = post_modified_message(verb="create", post=post)
    assert len(mail.alternatives) == 1
    alternative = mail.alternatives[0]
    assert isinstance(alternative, EmailAlternative)
    assert alternative.mimetype == "text/html"


def test_html_body_content(settings):
    """The HTML version of the message includes the expected content."""
    post = PostFactory.build()
    mail = post_modified_message(verb="create", post=post)
    html_message = mail.alternatives[0]
    assert isinstance(html_message, EmailAlternative)
    assert isinstance(html_message.content, str)
    assertInHTML("<title>Post Created - Changelog</title>", html_message.content)
    assertInHTML(settings.APP_URL, html_message.content)


def test_sender_email_config(settings):
    """The sender's email address is read from settings."""
    settings.EMAIL_SENDER_ADDRESS = "admin@changelog.com"
    mail = post_modified_message(verb="create", post=PostFactory.build())
    assert mail.from_email == settings.EMAIL_SENDER_ADDRESS


def test_recipient_email_config(settings):
    """The recipients's email address is read from settings."""
    settings.EMAIL_RECIPIENT_ADDRESS = "admin@gmail.com"
    mail = post_modified_message(verb="create", post=PostFactory.build())
    assert len(mail.to) == 1
    assert mail.to[0] == settings.EMAIL_RECIPIENT_ADDRESS
