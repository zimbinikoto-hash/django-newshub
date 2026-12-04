"""
Custom REST API permissions for the NewsHub application.

Controls access to articles and newsletters based on user roles,
authentication status, and content ownership.
"""
from rest_framework.permissions import BasePermission, SAFE_METHODS

from .models import Article, CustomUser


class IsJournalistOrReadOnly(BasePermission):
    """
    Allow everyone to read.
    Only journalists can create articles.
    """

    def has_permission(self, request, view):
        """Check whether the user can access the requested action."""
        if request.method in SAFE_METHODS:
            return True

        return (
            request.user.is_authenticated
            and request.user.role == CustomUser.Role.JOURNALIST
        )


class IsArticleAuthorOrReadOnly(BasePermission):
    """
    Allow journalists to edit or delete only their own articles.
    """

    def has_object_permission(self, request, view, obj):
        """Check whether the user can modify the article."""
        if request.method in SAFE_METHODS:
            return True

        return obj.author == request.user


class IsReader(BasePermission):
    """Allow access only to authenticated readers."""

    def has_permission(self, request, view):
        """Check whether the authenticated user is a reader."""
        return (
            request.user.is_authenticated
            and request.user.role == CustomUser.Role.READER
        )


class IsEditor(BasePermission):
    """Allow access only to authenticated editors."""

    def has_permission(self, request, view):
        """Check whether the authenticated user is an editor."""
        return (
            request.user.is_authenticated
            and request.user.role == CustomUser.Role.EDITOR
        )


class IsEditorOrJournalistAuthor(BasePermission):
    """Allow editors and journalists to modify articles appropriately."""

    def has_permission(self, request, view):
        """Check whether the user can perform the requested action."""
        if request.method in SAFE_METHODS:
            return True

        return (
            request.user.is_authenticated
            and request.user.role in [
                CustomUser.Role.EDITOR,
                CustomUser.Role.JOURNALIST,
            ]
        )

    def has_object_permission(self, request, view, obj):
        """Check object-level permissions for articles and newsletters."""
        if request.method in SAFE_METHODS:
            return True

        if request.user.role == CustomUser.Role.EDITOR:
            if isinstance(obj, Article):
                return (
                    obj.publisher is not None
                    and obj.publisher.editors.filter(
                        id=request.user.id
                    ).exists()
                )

            return True

        return obj.author == request.user
