
from django import forms

from .models import Article, Newsletter


class NewsletterForm(forms.ModelForm):
    """
    Form for creating and updating newsletters.
    """

    class Meta:
        model = Newsletter
        fields = ['title', 'description', 'articles']


class ArticleForm(forms.ModelForm):
    """
    Form for journalists to create and update news articles.
    """

    class Meta:
        model = Article
        fields = ['title', 'content', 'publisher']