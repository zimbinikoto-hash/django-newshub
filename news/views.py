from django.contrib.auth import login
from rest_framework.authtoken.models import Token
import requests
from .utils import send_article_approval_email
from functools import wraps
from django.core.exceptions import PermissionDenied
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from .forms import (
    ArticleForm,
    NewsletterForm,
    CustomUserCreationForm,
)

from .models import Article, CustomUser, Newsletter, Publisher
APPROVED_API_URL = 'http://127.0.0.1:8000/api/approved/'


def register(request):
    """Register a new user and log them in."""
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('article_list')
    else:
        form = CustomUserCreationForm()

    return render(
        request,
        'registration/register.html',
        {'form': form}
    )

# --------------------------------------------------
# ROLE AND PERMISSION HELPERS
# --------------------------------------------------


def journalist_or_editor(user):
    """
    Check whether a user is an authenticated journalist or editor.
    """
    return (
        user.is_authenticated
        and user.role in [
            CustomUser.Role.JOURNALIST,
            CustomUser.Role.EDITOR,
        ]
    )


def reader_required(user):
    """
    Check whether a user is an authenticated reader.
    """
    return (
        user.is_authenticated
        and user.role == CustomUser.Role.READER
    )


def newsletter_permission_required(view_func):
    """
    Restrict access to authenticated journalists and editors.
    """
    @wraps(view_func)
    @login_required
    def wrapper(request, *args, **kwargs):
        """Check permissions before calling the newsletter view."""
        if not journalist_or_editor(request.user):
            raise PermissionDenied

        return view_func(request, *args, **kwargs)

    return wrapper


def reader_permission_required(view_func):
    """
    Restrict access to authenticated readers only.
    """
    @wraps(view_func)
    @login_required
    def wrapper(request, *args, **kwargs):
        """Check reader permissions before calling the view."""
        if not reader_required(request.user):
            raise PermissionDenied

        return view_func(request, *args, **kwargs)

    return wrapper


# --------------------------------------------------
# ARTICLE VIEWS
# --------------------------------------------------

def article_list(request):
    """
    Display all approved news articles.
    """
    articles = Article.objects.filter(
        approved=True
    ).order_by('-created_at')

    return render(
        request,
        'news/article_list.html',
        {'articles': articles}
    )


def article_detail(request, article_id):
    """
    Display the details of an approved article.
    """
    article = get_object_or_404(
        Article,
        id=article_id,
        approved=True
    )

    return render(
        request,
        'news/article_detail.html',
        {'article': article}
    )


@login_required
def article_create(request):
    """
    Allow journalists to submit articles for editorial approval.
    """
    if request.user.role != CustomUser.Role.JOURNALIST:
        raise PermissionDenied

    if request.method == 'POST':
        form = ArticleForm(request.POST)

        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.approved = False
            article.save()

            return redirect('article_list')
    else:
        form = ArticleForm()

    return render(
        request,
        'news/article_form.html',
        {
            'form': form,
            'page_title': 'Submit News Article',
            'button_text': 'Submit Article',
        }
    )


@login_required
def pending_articles(request):
    """
    Display articles awaiting editorial approval.
    Only editors can access this page.
    """
    if request.user.role != CustomUser.Role.EDITOR:
        raise PermissionDenied

    articles = Article.objects.filter(
        approved=False
    ).order_by('-created_at')

    return render(
        request,
        'news/pending_articles.html',
        {'articles': articles}
    )


@login_required
def approve_article(request, article_id):
    """
    Allow editors to approve submitted articles.
    Notify subscribers and send approved article details to the API.
    """
    if request.user.role != CustomUser.Role.EDITOR:
        raise PermissionDenied

    if request.method == 'POST':
        article = get_object_or_404(
            Article,
            id=article_id,
            approved=False
        )

        article.approved = True
        article.save()

        send_article_approval_email(article, request)

        token, created = Token.objects.get_or_create(
            user=request.user
        )

        requests.post(
            APPROVED_API_URL,
            json={'article_id': article.id},
            headers={
                'Authorization': f'Token {token.key}'
            },
            timeout=10
        )

    return redirect('pending_articles')

# --------------------------------------------------
# NEWSLETTER VIEWS
# --------------------------------------------------


@newsletter_permission_required
def newsletter_list(request):
    """
    Display available newsletters to authorised users.
    """
    newsletters = Newsletter.objects.all().order_by('-created_at')

    return render(
        request,
        'news/newsletter_list.html',
        {'newsletters': newsletters}
    )


@newsletter_permission_required
def newsletter_create(request):
    """
    Allow journalists and editors to create newsletters.
    """
    if request.method == 'POST':
        form = NewsletterForm(request.POST)

        if form.is_valid():
            newsletter = form.save(commit=False)
            newsletter.author = request.user
            newsletter.save()
            form.save_m2m()

            return redirect('newsletter_list')
    else:
        form = NewsletterForm()

    return render(
        request,
        'news/newsletter_form.html',
        {
            'form': form,
            'page_title': 'Create Newsletter',
            'button_text': 'Publish Newsletter',
        }
    )


@newsletter_permission_required
def newsletter_update(request, newsletter_id):
    """
    Allow the newsletter author to update their newsletter.
    """
    newsletter = get_object_or_404(
        Newsletter,
        id=newsletter_id,
        author=request.user
    )

    if request.method == 'POST':
        form = NewsletterForm(
            request.POST,
            instance=newsletter
        )

        if form.is_valid():
            form.save()
            return redirect('newsletter_list')
    else:
        form = NewsletterForm(instance=newsletter)

    return render(
        request,
        'news/newsletter_form.html',
        {
            'form': form,
            'page_title': 'Update Newsletter',
            'button_text': 'Save Changes',
        }
    )


@newsletter_permission_required
def newsletter_delete(request, newsletter_id):
    """
    Allow the newsletter author to delete their newsletter.
    """
    newsletter = get_object_or_404(
        Newsletter,
        id=newsletter_id,
        author=request.user
    )

    if request.method == 'POST':
        newsletter.delete()
        return redirect('newsletter_list')

    return render(
        request,
        'news/newsletter_confirm_delete.html',
        {'newsletter': newsletter}
    )


# --------------------------------------------------
# SUBSCRIPTION VIEWS
# --------------------------------------------------

@reader_permission_required
def subscription_list(request):
    """
    Display publishers and journalists available for subscription.
    """
    publishers = Publisher.objects.all().order_by('name')

    journalists = CustomUser.objects.filter(
        role=CustomUser.Role.JOURNALIST
    ).order_by('username')

    return render(
        request,
        'news/subscription_list.html',
        {
            'publishers': publishers,
            'journalists': journalists,
        }
    )


@reader_permission_required
def subscribe_publisher(request, publisher_id):
    """
    Allow readers to subscribe to or unsubscribe from publishers.
    """
    if request.method == 'POST':
        publisher = get_object_or_404(
            Publisher,
            id=publisher_id
        )

        if request.user.subscribed_publishers.filter(
            id=publisher_id
        ).exists():
            request.user.subscribed_publishers.remove(publisher)
        else:
            request.user.subscribed_publishers.add(publisher)

    return redirect('subscription_list')


@reader_permission_required
def subscribe_journalist(request, journalist_id):
    """
    Allow readers to subscribe to or unsubscribe from journalists.
    """
    if request.method == 'POST':
        journalist = get_object_or_404(
            CustomUser,
            id=journalist_id,
            role=CustomUser.Role.JOURNALIST
        )

        if request.user.subscribed_journalists.filter(
            id=journalist_id
        ).exists():
            request.user.subscribed_journalists.remove(journalist)
        else:
            request.user.subscribed_journalists.add(journalist)

    return redirect('subscription_list')
