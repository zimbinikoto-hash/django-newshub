"""
Signals for the NewsHub application.

Automatically assigns users to Django groups based on their
roles and creates role groups with the appropriate permissions.
"""
from django.contrib.auth.models import Group, Permission
from django.db.models.signals import post_migrate, post_save
from django.dispatch import receiver

from .models import CustomUser


@receiver(post_save, sender=CustomUser)
def assign_user_to_group(sender, instance, created, **kwargs):
    """
    Assigns a user to the Django Group matching their role.
    """

    group_name = instance.get_role_display()

    group, _ = Group.objects.get_or_create(name=group_name)

    instance.groups.clear()
    instance.groups.add(group)


@receiver(post_migrate)
def create_role_groups(sender, **kwargs):
    """Create role groups and assign their model permissions."""
    if sender.name != 'news':
        return

    reader_group, _ = Group.objects.get_or_create(name='Reader')
    journalist_group, _ = Group.objects.get_or_create(name='Journalist')
    editor_group, _ = Group.objects.get_or_create(name='Editor')

    # Reader permissions
    reader_permissions = Permission.objects.filter(
        content_type__app_label='news',
        codename__in=[
            'view_article',
            'view_newsletter',
            'view_publisher',
        ]
    )
    reader_group.permissions.set(reader_permissions)

    # Journalist permissions
    journalist_permissions = Permission.objects.filter(
        content_type__app_label='news',
        codename__in=[
            'view_article',
            'add_article',
            'change_article',
            'view_newsletter',
            'add_newsletter',
            'change_newsletter',
            'view_publisher',
        ]
    )
    journalist_group.permissions.set(journalist_permissions)

    # Editor permissions
    editor_permissions = Permission.objects.filter(
        content_type__app_label='news',
        codename__in=[
            'view_article',
            'add_article',
            'change_article',
            'delete_article',
            'approve_article',
            'view_newsletter',
            'add_newsletter',
            'change_newsletter',
            'delete_newsletter',
            'view_publisher',
            'add_publisher',
            'change_publisher',
        ]
    )
    editor_group.permissions.set(editor_permissions)
