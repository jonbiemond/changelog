"""Django Forms for the core app."""

from functools import partial

from django import forms
from django.db import transaction

from changelog.core import tasks
from changelog.core.models import Post


class PostForm(forms.ModelForm):
    """Handle creating a new Post instance."""

    message = forms.CharField(
        widget=forms.Textarea(attrs={"placeholder": "Post a message"})
    )

    class Meta:
        model = Post
        fields = ("message",)

    def save(self, commit: bool = True) -> Post:
        """Send an email once the Post is saved for new Posts."""
        is_insert = self.instance.id is None
        instance = super().save(commit=commit)

        if is_insert:
            transaction.on_commit(
                partial(
                    tasks.send_post_modified_email.enqueue,
                    verb="create",
                    post_id=instance.pk,
                )
            )

        return instance
