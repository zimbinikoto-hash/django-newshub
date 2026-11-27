
from django.contrib.auth import views as auth_views
from django.urls import path

from . import views


urlpatterns = [
    # Article URLs
    path('', views.article_list, name='article_list'),
    path(
        'article/<int:article_id>/',
        views.article_detail,
        name='article_detail'
    ),
    path(
        'article/create/',
        views.article_create,
        name='article_create'
    ),

    # Newsletter URLs
    path(
        'newsletters/',
        views.newsletter_list,
        name='newsletter_list'
    ),
    path(
        'newsletters/create/',
        views.newsletter_create,
        name='newsletter_create'
    ),
    path(
        'newsletters/<int:newsletter_id>/edit/',
        views.newsletter_update,
        name='newsletter_update'
    ),
    path(
        'newsletters/<int:newsletter_id>/delete/',
        views.newsletter_delete,
        name='newsletter_delete'
    ),

    # Authentication URLs
    path(
        'accounts/login/',
        auth_views.LoginView.as_view(
            template_name='registration/login.html'
        ),
        name='login'
    ),
    path(
        'accounts/logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),
    path(
        'accounts/register/',
        views.register,
        name='register'
    ),
    


    # Subscription URLs
    path(
        'subscriptions/',
        views.subscription_list,
        name='subscription_list'
    ),
    path(
        'subscribe/publisher/<int:publisher_id>/',
        views.subscribe_publisher,
        name='subscribe_publisher'
    ),
    path(
        'subscribe/journalist/<int:journalist_id>/',
        views.subscribe_journalist,
        name='subscribe_journalist'
    ),

    path(
        'articles/pending/',
        views.pending_articles,
        name='pending_articles'
    ),

    path(
        'article/<int:article_id>/approve/',
        views.approve_article,
        name='approve_article'
    ),
]