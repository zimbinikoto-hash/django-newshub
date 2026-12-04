"""
Django admin configuration for the NewsHub application.

Registers and configures administrative interfaces for users,
publishers, articles, and newsletters.
"""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import CustomUser, Publisher, Article, Newsletter


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    """Manage users and their assigned roles."""

    fieldsets = UserAdmin.fieldsets + (
        ('Role Information', {'fields': ('role',)}),
        ('Subscriptions', {
            'fields': (
                'subscribed_publishers',
                'subscribed_journalists',
            )
        }),
    )


@admin.register(Publisher)
class PublisherAdmin(admin.ModelAdmin):
    """Manage news publishers."""

    list_display = ('name', 'website', 'created_at')
    search_fields = ('name',)


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    """Manage news articles and their approval status."""

    list_display = ('title', 'author', 'publisher', 'approved', 'created_at')
    list_filter = ('approved', 'created_at')
    search_fields = ('title', 'content')


@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    """Manage curated newsletters."""

    list_display = ('title', 'author', 'created_at')
    search_fields = ('title', 'description')
    filter_horizontal = ('articles',)
