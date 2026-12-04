"""
API views for the NewsHub application.

Provides REST API endpoints for authentication, articles,
newsletters, subscriptions, publishers, and article approvals.
"""
from rest_framework.permissions import (
    IsAuthenticated,
    IsAuthenticatedOrReadOnly,
)
from rest_framework import generics
from rest_framework.authtoken.models import Token
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.response import Response

from .api_permissions import (
    IsEditor,
    IsEditorOrJournalistAuthor,
    IsJournalistOrReadOnly,
    IsReader,
)
from .models import Article, CustomUser, Newsletter, Publisher
from .serializers import (
    ArticleSerializer,
    NewsletterSerializer,
    PublisherSerializer,
)


class CustomAuthToken(ObtainAuthToken):
    """Generate an authentication token for a user."""

    def post(self, request, *args, **kwargs):
        """Authenticate a user and return their token and profile."""
        serializer = self.serializer_class(
            data=request.data,
            context={'request': request}
        )

        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data['user']
        token, created = Token.objects.get_or_create(
            user=user
        )

        return Response({
            'token': token.key,
            'user_id': user.pk,
            'username': user.username,
            'role': user.role,
        })


class ArticleListCreateAPIView(generics.ListCreateAPIView):
    """List approved articles and allow journalists to submit articles."""

    serializer_class = ArticleSerializer
    permission_classes = [
        IsAuthenticatedOrReadOnly,
        IsJournalistOrReadOnly,
    ]

    def get_queryset(self):
        """Return approved articles ordered by creation date."""
        return Article.objects.filter(
            approved=True
        ).order_by('-created_at')

    def perform_create(self, serializer):
        """Save a submitted article as pending under its author."""
        serializer.save(
            author=self.request.user,
            approved=False
        )


class ArticleDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update or delete an article."""

    serializer_class = ArticleSerializer
    permission_classes = [
        IsAuthenticatedOrReadOnly,
        IsEditorOrJournalistAuthor,
    ]

    def get_queryset(self):
        """Return articles according to the user's role."""
        if (
            self.request.user.is_authenticated
            and self.request.user.role == CustomUser.Role.JOURNALIST
        ):
            return Article.objects.filter(
                author=self.request.user
            )

        return Article.objects.filter(approved=True)


class SubscribedArticlesAPIView(generics.ListAPIView):
    """Return approved articles from followed journalists and publishers."""

    serializer_class = ArticleSerializer
    permission_classes = [IsAuthenticated, IsReader]

    def get_queryset(self):
        """Return approved articles from the reader's subscriptions."""
        reader = self.request.user

        journalist_articles = Article.objects.filter(
            author__in=reader.subscribed_journalists.all(),
            approved=True
        )

        publisher_articles = Article.objects.filter(
            publisher__in=reader.subscribed_publishers.all(),
            approved=True
        )

        return (
            journalist_articles | publisher_articles
        ).distinct().order_by('-created_at')


class NewsletterListAPIView(generics.ListCreateAPIView):
    """Return newsletters to authenticated users."""

    serializer_class = NewsletterSerializer
    queryset = Newsletter.objects.all().order_by('-created_at')
    permission_classes = [IsAuthenticated, IsEditorOrJournalistAuthor]

    def perform_create(self, serializer):
        """Save a newsletter with the authenticated user as author."""
        serializer.save(author=self.request.user)


class NewsletterDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    """Retrieve, update or delete a newsletter."""

    serializer_class = NewsletterSerializer
    queryset = Newsletter.objects.all()
    permission_classes = [
        IsAuthenticated,
        IsEditorOrJournalistAuthor,
    ]


class ApprovedArticleAPIView(generics.CreateAPIView):
    """Receive approved article details from the approval view."""

    serializer_class = ArticleSerializer
    permission_classes = [IsAuthenticated, IsEditor]

    def get_queryset(self):
        """Return an empty queryset because
        this endpoint creates no records."""
        return Article.objects.none()

    def create(self, request, *args, **kwargs):
        """Verify an approved article and return its details."""
        article_id = request.data.get('article_id')

        article = generics.get_object_or_404(
            Article,
            id=article_id,
            approved=True
        )

        return Response({
            'message': 'Approved article received successfully.',
            'article_id': article.id,
            'title': article.title,
        })


class PublisherListAPIView(generics.ListAPIView):
    """Return all publishers to authenticated users."""

    serializer_class = PublisherSerializer
    queryset = Publisher.objects.all().order_by('name')
    permission_classes = [IsAuthenticated]
