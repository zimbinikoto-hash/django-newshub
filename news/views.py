
from functools import wraps

import requests

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from rest_framework.authtoken.models import Token

from .forms import (
    ArticleForm,
    CustomUserCreationForm,
    NewsletterForm,
    PublisherForm,
    PublisherStaffForm,
)
from .models import Article, CustomUser, Newsletter, Publisher
from .utils import send_article_approval_email


APPROVED_API_URL = 'http://127.0.0.1:8000/api/approved/'


# --------------------------------------------------
# ROLE AND PERMISSION HELPERS
# --------------------------------------------------

def role_required(*roles):
    """Allow access only to authenticated users with specified roles."""

    def decorator(view_func):

        @login_required
        @wraps(view_func)
        def wrapper(request, *args, **kwargs):

            if request.user.role not in roles:
                raise PermissionDenied

            return view_func(request, *args, **kwargs)

        return wrapper

    return decorator


def journalist_or_editor(user):
    """Check whether the user is a journalist or editor."""

    return (
        user.is_authenticated
        and user.role in [
            CustomUser.Role.JOURNALIST,
            CustomUser.Role.EDITOR,
        ]
    )


def reader_required(user):
    """Check whether the user is a reader."""

    return (
        user.is_authenticated
        and user.role == CustomUser.Role.READER
    )


def publisher_required(user):
    """Check whether the user is a publisher."""

    return (
        user.is_authenticated
        and user.role == CustomUser.Role.PUBLISHER
    )


def reader_permission_required(view_func):
    """Restrict access to readers."""

    @login_required
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if not reader_required(request.user):
            raise PermissionDenied

        return view_func(request, *args, **kwargs)

    return wrapper


def publisher_permission_required(view_func):
    """Restrict access to publishers."""

    @login_required
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):

        if not publisher_required(request.user):
            raise PermissionDenied

        return view_func(request, *args, **kwargs)

    return wrapper


# --------------------------------------------------
# AUTHENTICATION
# --------------------------------------------------

class CustomLoginView(LoginView):
    """Redirect users to their dashboard after login."""

    template_name = 'registration/login.html'

    def get_success_url(self):
        return reverse('dashboard')


def register(request):
    """Register a new user and log them in."""

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            return redirect('dashboard')

    else:
        form = CustomUserCreationForm()

    return render(
        request,
        'registration/register.html',
        {'form': form},
    )


# --------------------------------------------------
# ROLE-BASED DASHBOARD
# --------------------------------------------------

@login_required
def dashboard(request):
    """Display a dashboard according to the user's role."""

    user = request.user

    context = {
        'role': user.role,
    }

    if user.role == CustomUser.Role.READER:

        context['subscribed_publishers'] = (
            user.subscribed_publishers.all()
        )

        context['subscribed_journalists'] = (
            user.subscribed_journalists.all()
        )

    elif user.role == CustomUser.Role.JOURNALIST:

        context['articles'] = Article.objects.filter(
            author=user
        ).order_by('-created_at')

        context['newsletters'] = Newsletter.objects.filter(
            author=user
        ).order_by('-created_at')

    elif user.role == CustomUser.Role.EDITOR:

        context['articles'] = Article.objects.all().order_by(
            '-created_at'
        )

        context['pending_articles'] = Article.objects.filter(
            approved=False
        ).order_by('-created_at')

        context['newsletters'] = Newsletter.objects.all().order_by(
            '-created_at'
        )

    elif user.role == CustomUser.Role.PUBLISHER:

        publisher = Publisher.objects.filter(
            owner=user
        ).first()

        context['publisher'] = publisher

        if publisher:
            context['journalists'] = publisher.journalists.all()
            context['editors'] = publisher.editors.all()

    return render(
        request,
        'news/dashboard.html',
        context,
    )


# --------------------------------------------------
# PUBLISHER MANAGEMENT
# --------------------------------------------------

@publisher_permission_required
def publisher_create(request):
    """Allow a publisher to create their organisation."""

    if Publisher.objects.filter(owner=request.user).exists():
        return redirect('dashboard')

    if request.method == 'POST':
        form = PublisherForm(request.POST)

        if form.is_valid():
            publisher = form.save(commit=False)
            publisher.owner = request.user
            publisher.save()

            return redirect('dashboard')

    else:
        form = PublisherForm()

    return render(
        request,
        'news/publisher_form.html',
        {
            'form': form,
            'page_title': 'Create Your Publishing Organisation',
        },
    )


@publisher_permission_required
def publisher_manage_staff(request):
    """Allow a publisher to manage their own journalists and editors."""

    publisher = get_object_or_404(
        Publisher,
        owner=request.user,
    )

    if request.method == 'POST':
        form = PublisherStaffForm(request.POST)

        if form.is_valid():
            journalists = form.cleaned_data['journalists']
            editors = form.cleaned_data['editors']

            publisher.journalists.set(journalists)
            publisher.editors.set(editors)

            return redirect('dashboard')

    else:
        form = PublisherStaffForm(
            initial={
                'journalists': publisher.journalists.all(),
                'editors': publisher.editors.all(),
            }
        )

    return render(
        request,
        'news/publisher_staff.html',
        {
            'form': form,
            'publisher': publisher,
        },
    )


# --------------------------------------------------
# ARTICLE VIEWS
# --------------------------------------------------

def article_list(request):
    """Display all approved news articles."""

    articles = Article.objects.filter(
        approved=True
    ).order_by('-created_at')

    return render(
        request,
        'news/article_list.html',
        {'articles': articles},
    )


def article_detail(request, article_id):
    """Display approved articles and authorised pending articles."""

    article = get_object_or_404(
        Article,
        id=article_id,
    )

    if not article.approved:

        if not request.user.is_authenticated:
            raise PermissionDenied

        if request.user.role == CustomUser.Role.JOURNALIST:
            if article.author != request.user:
                raise PermissionDenied

        elif request.user.role != CustomUser.Role.EDITOR:
            raise PermissionDenied

    return render(
        request,
        'news/article_detail.html',
        {'article': article},
    )


@role_required(CustomUser.Role.JOURNALIST)
def article_create(request):
    """Allow journalists to submit articles for approval."""

    if request.method == 'POST':
        form = ArticleForm(request.POST)

        if form.is_valid():
            article = form.save(commit=False)
            article.author = request.user
            article.approved = False
            article.save()

            return redirect('dashboard')

    else:
        form = ArticleForm()

    return render(
        request,
        'news/article_form.html',
        {
            'form': form,
            'page_title': 'Submit News Article',
            'button_text': 'Submit Article',
        },
    )


@role_required(
    CustomUser.Role.JOURNALIST,
    CustomUser.Role.EDITOR,
)
def article_update(request, article_id):
    """Journalists edit their own articles; editors edit any article."""

    article = get_object_or_404(
        Article,
        id=article_id,
    )

    if (
        request.user.role == CustomUser.Role.JOURNALIST
        and article.author != request.user
    ):
        raise PermissionDenied

    if request.method == 'POST':
        form = ArticleForm(
            request.POST,
            instance=article,
        )

        if form.is_valid():
            form.save()
            return redirect('article_detail', article_id=article.id)

    else:
        form = ArticleForm(instance=article)

    return render(
        request,
        'news/article_form.html',
        {
            'form': form,
            'page_title': 'Update News Article',
            'button_text': 'Save Changes',
        },
    )


@role_required(
    CustomUser.Role.JOURNALIST,
    CustomUser.Role.EDITOR,
)
def article_delete(request, article_id):
    """Journalists delete their own articles; editors delete any article."""

    article = get_object_or_404(
        Article,
        id=article_id,
    )

    if (
        request.user.role == CustomUser.Role.JOURNALIST
        and article.author != request.user
    ):
        raise PermissionDenied

    if request.method == 'POST':
        article.delete()
        return redirect('dashboard')

    return render(
        request,
        'news/article_confirm_delete.html',
        {'article': article},
    )


@role_required(CustomUser.Role.EDITOR)
def pending_articles(request):
    """Display articles awaiting editorial approval."""

    articles = Article.objects.filter(
        approved=False
    ).order_by('-created_at')

    return render(
        request,
        'news/pending_articles.html',
        {'articles': articles},
    )


@role_required(CustomUser.Role.EDITOR)
def approve_article(request, article_id):
    """Allow editors to approve articles and notify subscribers."""

    if request.method == 'POST':

        article = get_object_or_404(
            Article,
            id=article_id,
            approved=False,
        )

        article.approved = True
        article.save()

        send_article_approval_email(article, request)

        token, _ = Token.objects.get_or_create(
            user=request.user,
        )

        try:
            requests.post(
                APPROVED_API_URL,
                json={'article_id': article.id},
                headers={
                    'Authorization': f'Token {token.key}',
                },
                timeout=10,
            )
        except requests.RequestException:
            # The article remains approved even if the API is unavailable.
            pass

    return redirect('pending_articles')


# --------------------------------------------------
# NEWSLETTER VIEWS
# --------------------------------------------------

@role_required(
    CustomUser.Role.READER,
    CustomUser.Role.JOURNALIST,
    CustomUser.Role.EDITOR,
)
def newsletter_list(request):
    """Allow readers, journalists and editors to view newsletters."""

    newsletters = Newsletter.objects.all().order_by('-created_at')

    return render(
        request,
        'news/newsletter_list.html',
        {'newsletters': newsletters},
    )


@role_required(CustomUser.Role.JOURNALIST)
def newsletter_create(request):
    """Allow journalists to create newsletters."""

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
        },
    )


@role_required(
    CustomUser.Role.JOURNALIST,
    CustomUser.Role.EDITOR,
)
def newsletter_update(request, newsletter_id):
    """Journalists edit their own newsletters; editors edit any newsletter."""

    newsletter = get_object_or_404(
        Newsletter,
        id=newsletter_id,
    )

    if (
        request.user.role == CustomUser.Role.JOURNALIST
        and newsletter.author != request.user
    ):
        raise PermissionDenied

    if request.method == 'POST':
        form = NewsletterForm(
            request.POST,
            instance=newsletter,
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
        },
    )


@role_required(
    CustomUser.Role.JOURNALIST,
    CustomUser.Role.EDITOR,
)
def newsletter_delete(request, newsletter_id):
    """Journalists delete their own newsletters;
    editors delete any newsletter."""

    newsletter = get_object_or_404(
        Newsletter,
        id=newsletter_id,
    )

    if (
        request.user.role == CustomUser.Role.JOURNALIST
        and newsletter.author != request.user
    ):
        raise PermissionDenied

    if request.method == 'POST':
        newsletter.delete()
        return redirect('newsletter_list')

    return render(
        request,
        'news/newsletter_confirm_delete.html',
        {'newsletter': newsletter},
    )


# --------------------------------------------------
# SUBSCRIPTION VIEWS
# --------------------------------------------------

@reader_permission_required
def subscription_list(request):
    """Display publishers and journalists available for subscription."""

    publishers = Publisher.objects.all().order_by('name')

    journalists = CustomUser.objects.filter(
        role=CustomUser.Role.JOURNALIST
    ).order_by('username')

    subscribed_publishers = request.user.subscribed_publishers.all()
    subscribed_journalists = request.user.subscribed_journalists.all()

    return render(
        request,
        'news/subscription_list.html',
        {
            'publishers': publishers,
            'journalists': journalists,
            'subscribed_publishers': subscribed_publishers,
            'subscribed_journalists': subscribed_journalists,
        },
    )


@reader_permission_required
def subscribe_publisher(request, publisher_id):
    """Toggle a reader's publisher subscription."""

    if request.method != 'POST':
        return redirect('subscription_list')

    publisher = get_object_or_404(Publisher, id=publisher_id)

    if request.user.subscribed_publishers.filter(
        id=publisher_id
    ).exists():
        request.user.subscribed_publishers.remove(publisher)
    else:
        request.user.subscribed_publishers.add(publisher)

    return redirect('subscription_list')


@reader_permission_required
def subscribe_journalist(request, journalist_id):
    """Toggle a reader's journalist subscription."""

    if request.method != 'POST':
        return redirect('subscription_list')

    journalist = get_object_or_404(
        CustomUser,
        id=journalist_id,
        role=CustomUser.Role.JOURNALIST,
    )

    if request.user.subscribed_journalists.filter(
        id=journalist_id
    ).exists():
        request.user.subscribed_journalists.remove(journalist)
    else:
        request.user.subscribed_journalists.add(journalist)

    return redirect('subscription_list')
