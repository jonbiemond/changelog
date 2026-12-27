"""Integration tests asserting views return the expected response."""

import datetime as dt
from http import HTTPStatus
from unittest.mock import Mock
from zoneinfo import ZoneInfo

import pytest
import time_machine
from django.urls import reverse
from pytest_django.asserts import assertContains, assertNotContains, assertTemplateUsed

from changelog.core.models import Post
from tests.factories import PostFactory

utc_tz = ZoneInfo("UTC")


@pytest.mark.django_db
@time_machine.travel(dt.datetime(2026, 11, 25, 8, tzinfo=utc_tz))
def test_get_response(client):
    """The response is okay and contains the expected content."""
    post = PostFactory.create()
    response = client.get(reverse("index"))
    assert response.status_code == HTTPStatus.OK
    assertContains(response, "form")
    assertContains(response, post.message)
    assertContains(response, "Nov. 25, 2026, 8 a.m.")
    assert response.context["form"] is not None


@pytest.mark.django_db
def test_create_new_post(client):
    """The response is okay and creates a new Post instance."""
    data = {"message": "A new post."}
    response = client.post(reverse("index"), data=data, headers={"Hx-Request": "true"})
    assert response.status_code == HTTPStatus.OK
    assert Post.objects.count() == 1
    assertContains(response, 'id="id_message"')


@pytest.mark.django_db
def test_post_invalid_data(client):
    """The response is okay and no Post is created."""
    data = {"message": ""}
    response = client.post(reverse("index"), data=data, headers={"Hx-Request": "true"})
    assert response.status_code == HTTPStatus.OK
    assert Post.objects.count() == 0
    assertContains(response, 'id="id_message"')
    assert response.headers["HX-Reswap"] == "none"


@pytest.mark.django_db
def test_post_must_be_htmx_request(client):
    """The response is bad for requests without HTMX headers."""
    data = {"message": "Posting on main."}
    response = client.post(reverse("index"), data=data)
    assert response.status_code == HTTPStatus.BAD_REQUEST
    assert response.content == b"Must be an HTMX request."
    assert Post.objects.count() == 0


@pytest.mark.django_db
def test_delete_post(client):
    """The response is okay and deletes the Post instance."""
    post = PostFactory.create()
    response = client.delete(
        reverse("post-delete", kwargs={"pk": post.pk}), headers={"Hx-Request": "true"}
    )
    assert response.status_code == HTTPStatus.OK
    assert not Post.objects.filter(pk=post.pk)


@pytest.mark.django_db
def test_delete_post_only_accepts_delete_requests(client):
    """The response is not allowed."""
    response = client.get(reverse("post-delete", kwargs={"pk": 1}))
    assert response.status_code == HTTPStatus.METHOD_NOT_ALLOWED


@pytest.mark.django_db
def test_delete_non_existant_post(client):
    """The response is okay."""
    response = client.delete(
        reverse("post-delete", kwargs={"pk": 0}), headers={"Hx-Request": "true"}
    )
    assert response.status_code == HTTPStatus.OK


@pytest.mark.django_db
def test_create_post_ratelimit_response(monkeypatch, client):
    """The response is 429, no post is created and the user is informed."""
    monkeypatch.setattr(
        "changelog.core.views.exceeds_ratelimit", Mock(return_value=True)
    )
    data = {"message": "ratelimited"}
    response = client.post(reverse("index"), data=data, headers={"Hx-Request": "true"})
    assert Post.objects.filter(message="ratelimited").count() == 0
    assertContains(
        response,
        "Request limit reached, please wait a minute before trying again.",
        status_code=HTTPStatus.TOO_MANY_REQUESTS,
    )


@pytest.mark.django_db
def test_delete_post_ratelimit_response(monkeypatch, client):
    """The response is 429, no post is deleted and the user is informed."""
    monkeypatch.setattr(
        "changelog.core.views.exceeds_ratelimit", Mock(return_value=True)
    )
    post = PostFactory.create()
    response = client.delete(
        reverse("post-delete", kwargs={"pk": post.pk}), headers={"Hx-Request": "true"}
    )
    assert Post.objects.get(pk=post.pk) is not None
    assertContains(
        response,
        "Request limit reached, please wait a minute before trying again.",
        status_code=HTTPStatus.TOO_MANY_REQUESTS,
    )


@pytest.mark.django_db
def test_delete_post_triggers_an_email(
    client, mailoutbox, django_capture_on_commit_callbacks
):
    """The response is okay, and an email is sent when the transaction commits."""
    post = PostFactory.create()
    with django_capture_on_commit_callbacks(execute=True):
        response = client.delete(
            reverse("post-delete", kwargs={"pk": post.pk}),
            headers={"Hx-Request": "true"},
        )
    assert response.status_code == HTTPStatus.OK
    assert len(mailoutbox) == 1
    email = mailoutbox[0]
    assert email.subject == "Post Deleted - Changelog"
    assert email.body_contains(post.message)


@pytest.mark.django_db
def test_delete_non_existant_post_does_not_trigger_an_email(
    client, mailoutbox, django_capture_on_commit_callbacks
):
    """The response is okay, and an email is not sent."""
    with django_capture_on_commit_callbacks(execute=True):
        response = client.delete(
            reverse("post-delete", kwargs={"pk": 0}), headers={"Hx-Request": "true"}
        )
    assert response.status_code == HTTPStatus.OK
    assert len(mailoutbox) == 0


@pytest.mark.django_db
def test_get_list_of_posts(client):
    """The response is okay and just contains the list of the posts."""
    post_1 = PostFactory.create()
    post_2 = PostFactory.create()
    response = client.get(reverse("post-list"), headers={"Hx-Request": "true"})
    assert response.status_code == HTTPStatus.OK
    assertTemplateUsed(response, "post-list")
    assertContains(response, f'id="post-{post_1.pk}"')
    assertContains(response, f'id="post-{post_2.pk}"')
    assertNotContains(response, "<head>")


@pytest.mark.django_db
def test_get_post_list_must_be_htmx_request(client):
    """The response is bad for requests without HTMX headers."""
    response = client.get(reverse("post-list"))
    assert response.status_code == HTTPStatus.BAD_REQUEST
    assert response.content == b"Must be an HTMX request."
