"""
Application configuration for the NewsHub application.

Registers the News application and loads its signal handlers
when Django starts.
"""
from django.apps import AppConfig


class NewsConfig(AppConfig):
    """Configure the News application."""

    default_auto_field = 'django.db.models.BigAutoField'
    name = 'news'

    def ready(self):
        """Load signal handlers when the application starts."""
        from . import signals  # noqa: F401
