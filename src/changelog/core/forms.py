"""Django Forms for the core app."""

from django import forms

from changelog.core.models import Post


class PostForm(forms.ModelForm):
    """Handle creating a new Post instance."""

    message = forms.CharField(
        widget=forms.Textarea(attrs={"placeholder": "Post a message"})
    )

    class Meta:
        model = Post
        fields = ("message",)
