from rest_framework.permissions import BasePermission, SAFE_METHODS

from .models import CustomUser


class IsJournalistOrReadOnly(BasePermission):
    """
    Allow everyone to read.
    Only journalists can create articles.
    """

    def has_permission(self, request, view):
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
        if request.method in SAFE_METHODS:
            return True

        return obj.author == request.user


class IsReader(BasePermission):
    """
    Allow access only to authenticated readers.
    """

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == CustomUser.Role.READER
        )


class IsEditor(BasePermission):
    """
    Allow access only to authenticated editors.
    """

    def has_permission(self, request, view):
        return (
            request.user.is_authenticated
            and request.user.role == CustomUser.Role.EDITOR
        )


class IsEditorOrJournalistAuthor(BasePermission):
    def has_permission(self, request, view):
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
        if request.method in SAFE_METHODS:
            return True

        if request.user.role == CustomUser.Role.EDITOR:
            return True

        return obj.author == request.user