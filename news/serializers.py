"""
Serializers for the NewsHub REST API.

Convert articles, newsletters, users, and publishers
between Django model instances and JSON representations.
"""
from rest_framework import serializers

from .models import Article, Newsletter, Publisher, CustomUser


class ArticleSerializer(serializers.ModelSerializer):
    """Convert Article objects to and from JSON."""

    author = serializers.StringRelatedField(read_only=True)

    class Meta:
        """Define the fields included in article serialization."""

        model = Article
        fields = [
            'id',
            'title',
            'content',
            'author',
            'publisher',
            'created_at',
            'approved',
        ]

        read_only_fields = [
            'id',
            'author',
            'created_at',
            'approved',
        ]


class NewsletterSerializer(serializers.ModelSerializer):
    """Convert Newsletter objects to and from JSON."""

    author = serializers.StringRelatedField(read_only=True)
    articles = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Article.objects.filter(approved=True),
        required=False
    )

    class Meta:
        """Define the fields included in newsletter serialization."""

        model = Newsletter
        fields = [
            'id',
            'title',
            'description',
            'author',
            'articles',
            'created_at',
        ]

        read_only_fields = [
            'id',
            'author',
            'created_at',
        ]


class UserSerializer(serializers.ModelSerializer):
    """Convert user objects to and from JSON."""

    class Meta:
        """Define the fields included in user serialization."""

        model = CustomUser
        fields = [
            'id',
            'username',
            'email',
            'role',
        ]
        read_only_fields = ['id']


class PublisherSerializer(serializers.ModelSerializer):
    """Convert publisher objects to and from JSON."""

    journalists = serializers.StringRelatedField(many=True, read_only=True)
    editors = serializers.StringRelatedField(many=True, read_only=True)

    class Meta:
        """Define the fields included in publisher serialization."""

        model = Publisher
        fields = [
            'id',
            'name',
            'description',
            'website',
            'journalists',
            'editors',
            'created_at',
        ]
        read_only_fields = ['id', 'created_at']
