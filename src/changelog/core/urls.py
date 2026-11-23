"""URL patterns for the core app."""

from django.urls import path

from changelog.core import views

urlpatterns = [
    path("", views.index, name="index"),
]
