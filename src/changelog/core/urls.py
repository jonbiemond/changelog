"""URL patterns for the core app."""

from django.urls import path

from changelog.core import views

urlpatterns = [
    path("", views.Index.as_view(), name="index"),
    path("post", views.PostList.as_view(), name="post-list"),
    path("post/<int:pk>/delete", views.PostDelete.as_view(), name="post-delete"),
]
