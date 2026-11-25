"""Django Forms for the core app."""

from django import forms

from changelog.core.models import Post


class PostForm(forms.ModelForm):
    """Handle creating a new Post instance."""

    class Meta:
        model = Post
        fields = ("message",)
