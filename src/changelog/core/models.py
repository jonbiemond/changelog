"""A Django Model for each database table in the core app."""

from django.db import models


class Post(models.Model):
    """A post in the changelog."""

    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("-created_at",)

    def __str__(self) -> str:
        """User facing representation."""
        return f"Post(id={self.id})"

    def __repr__(self) -> str:
        """Developer facing representation."""
        return f"Post(id={self.id})"
