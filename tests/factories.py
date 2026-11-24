"""Classes for generating model instances with fake data."""

import factory

from changelog.core.models import Post


class PostFactory(factory.django.DjangoModelFactory):
    """Generate a new Post instance."""

    class Meta:  # ty: ignore[incompatible-attribute-override]
        model = Post
        abstract = False

    message = factory.Faker("paragraph")
