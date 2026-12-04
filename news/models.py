"""
Database models for the NewsHub application.

Defines publishers, articles, newsletters, and custom users.
Includes relationships between news organisations, content
contributors, and readers.
"""

from django.db import models
from django.contrib.auth.models import AbstractUser


class Publisher(models.Model):
    """
    Represents a news organisation owned by a Publisher user.
    """

    name = models.CharField(max_length=255, unique=True)
    description = models.TextField(blank=True)
    website = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    owner = models.OneToOneField(
        'CustomUser',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='owned_publisher'
    )

    journalists = models.ManyToManyField(
        'CustomUser',
        blank=True,
        related_name='publisher_journalist_affiliations'
    )

    editors = models.ManyToManyField(
        'CustomUser',
        blank=True,
        related_name='publisher_editor_affiliations'
    )

    def __str__(self):
        """Return the publisher's name."""
        return self.name


class Article(models.Model):
    """
    Represents a news article written by a journalist.
    An article may belong to a publisher or be independent.
    """

    title = models.CharField(max_length=255)
    content = models.TextField()

    author = models.ForeignKey(
        'CustomUser',
        on_delete=models.CASCADE,
        related_name='articles'
    )

    publisher = models.ForeignKey(
        Publisher,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='articles'
    )

    created_at = models.DateTimeField(auto_now_add=True)
    approved = models.BooleanField(default=False)

    class Meta:
        """Define custom permissions for articles."""
        permissions = [
            ('approve_article', 'Can approve article'),
        ]

    def __str__(self):
        """Return the article title."""
        return self.title


class Newsletter(models.Model):
    """
    Represents a curated collection of news articles.
    Journalists and editors can create and manage newsletters.
    """

    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)

    author = models.ForeignKey(
        'CustomUser',
        on_delete=models.CASCADE,
        related_name='newsletters'
    )

    articles = models.ManyToManyField(
        Article,
        blank=True,
        related_name='newsletters'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """Return the newsletter title."""
        return self.title


class CustomUser(AbstractUser):
    """
    Custom user model with reader, journalist, editor and publisher roles.
    """

    class Role(models.TextChoices):
        """Define the available user roles."""
        READER = 'READER', 'Reader'
        JOURNALIST = 'JOURNALIST', 'Journalist'
        EDITOR = 'EDITOR', 'Editor'
        PUBLISHER = 'PUBLISHER', 'Publisher'

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.READER
    )

    subscribed_publishers = models.ManyToManyField(
        Publisher,
        blank=True,
        related_name='subscribed_readers'
    )

    subscribed_journalists = models.ManyToManyField(
        'self',
        symmetrical=False,
        blank=True,
        related_name='journalist_subscribers'
    )

    def __str__(self):
        """Return the username and assigned role."""
        return f"{self.username} ({self.role})"
