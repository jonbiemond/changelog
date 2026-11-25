"""Custom middleware to decorate requests or responses."""

import zoneinfo
lazy from collections.abc import Callable

from django.utils import timezone
lazy from django.http import HttpRequest, HttpResponse


class TimezoneMiddleware:
    """
    Return the response in the user's timezone.

    Necessary to render datetimes with the correct offset.
    The user's timezone is stored in a cookie set by JavaScript in base.html.
    """

    def __init__(self, get_response: Callable) -> None:
        """Set the function which handles getting the response."""
        self.get_response = get_response

    def __call__(self, request: HttpRequest) -> HttpResponse:
        """Read the timezone from cookies and activate it for the response."""
        tzname = request.COOKIES.get("timezone")
        # timezone.activate applies to the thread, deactivate to fallback to UTC
        if tzname is not None:
            timezone.activate(zoneinfo.ZoneInfo(tzname))
        else:
            timezone.deactivate()
        return self.get_response(request)
