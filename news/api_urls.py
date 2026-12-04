"""
URL configuration for the NewsHub REST API.

Maps API routes to views for authentication, articles,
newsletters, publishers, and article approval integration.
"""
from django.urls import path

from .api_views import (
    ArticleDetailAPIView,
    ArticleListCreateAPIView,
    ApprovedArticleAPIView,
    CustomAuthToken,
    SubscribedArticlesAPIView,
    NewsletterListAPIView,
    NewsletterDetailAPIView,
    PublisherListAPIView,
)


urlpatterns = [
    # Authentication
    path(
        'token/',
        CustomAuthToken.as_view(),
        name='api_token'
    ),

    # Articles
    path(
        'articles/',
        ArticleListCreateAPIView.as_view(),
        name='api_article_list'
    ),
    path(
        'articles/<int:pk>/',
        ArticleDetailAPIView.as_view(),
        name='api_article_detail'
    ),
    path(
        'articles/subscribed/',
        SubscribedArticlesAPIView.as_view(),
        name='api_subscribed_articles'
    ),

    # Newsletters
    path(
        'newsletters/',
        NewsletterListAPIView.as_view(),
        name='api_newsletter_list'
    ),
    path(
        'newsletters/<int:pk>/',
        NewsletterDetailAPIView.as_view(),
        name='api_newsletter_detail'
    ),

    path(
        'publishers/',
        PublisherListAPIView.as_view(),
        name='api_publisher_list'
    ),

    # Approval integration
    path(
        'approved/',
        ApprovedArticleAPIView.as_view(),
        name='api_approved_article'
    ),

]
