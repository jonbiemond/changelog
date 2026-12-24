"""Test custom middleware alters requests or responses."""

import pytest
from django.utils import timezone


@pytest.fixture
def deactivate_timezone():
    """Deactivate the Django timezone on test teardown."""
    yield
    timezone.deactivate()


def test_time_zone_is_read_from_cookies_and_activated(client, deactivate_timezone):  # noqa: ARG001
    """The middleware reads the timezone from the cookies and activates it."""
    client.cookies["timezone"] = "Europe/Zurich"
    client.get("invalid")
    assert timezone.get_current_timezone().key == "Europe/Zurich"
