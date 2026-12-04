"""
Utility functions for the NewsHub application.

Provides email notifications to readers when articles they
follow are approved.
"""
from django.core.mail import send_mail
from django.urls import reverse
from django.conf import settings


def send_article_approval_email(article, request):
    """
    Notify readers when an article they follow is approved.
    """

    recipients = set()

    # Get readers subscribed to the journalist.
    journalist_subscribers = (
        article.author.journalist_subscribers.all()
    )

    for reader in journalist_subscribers:
        if reader.email:
            recipients.add(reader.email)

    # Get readers subscribed to the publisher.
    if article.publisher:
        publisher_subscribers = (
            article.publisher.subscribed_readers.all()
        )

        for reader in publisher_subscribers:
            if reader.email:
                recipients.add(reader.email)

    # Stop if there are no valid email recipients.
    if not recipients:
        return

    article_url = request.build_absolute_uri(
        reverse('article_detail', args=[article.id])
    )

    send_mail(
        subject=f'New approved article: {article.title}',
        message=(
            f'An article you follow has been approved.\n\n'
            f'Title: {article.title}\n'
            f'Read it here: {article_url}'
        ),
        from_email=settings.DEFAULT_FROM_EMAIL,
        recipient_list=list(recipients),
        fail_silently=False,
    )
