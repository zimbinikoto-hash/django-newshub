from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

from django import forms

from .models import Article, CustomUser, Newsletter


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


class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = ('username', 'email', 'role')

    def clean_email(self):
        email = self.cleaned_data.get('email')

        if CustomUser.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "An account with this email address already exists."
            )

        return email
