"""
Forms used by the NewsHub application.

Provides forms for managing articles, newsletters, user registration,
publisher organisations, and publisher staff assignments.
"""

from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import (
    Article,
    CustomUser,
    Newsletter,
    Publisher,
)


class NewsletterForm(forms.ModelForm):
    """Form for creating and updating newsletters."""

    class Meta:
        model = Newsletter
        fields = ['title', 'description', 'articles']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['articles'].queryset = Article.objects.filter(
            approved=True
        ).order_by('-created_at')


class ArticleForm(forms.ModelForm):
    """Form for journalists to create and update articles."""

    class Meta:
        model = Article
        fields = ['title', 'content', 'publisher']

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)

        if user and user.role == CustomUser.Role.JOURNALIST:
            publishers = Publisher.objects.filter(
                journalists=user
            )

            self.fields['publisher'].queryset = publishers

            if publishers.exists():
                self.fields['publisher'].required = True

            if self.instance and self.instance.pk:
                self.fields['publisher'].disabled = True

        elif user and user.role == CustomUser.Role.EDITOR:
            self.fields['publisher'].disabled = True


class CustomUserCreationForm(UserCreationForm):
    """Form for registering users with a selected role."""

    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = ('username', 'email', 'role')

    def clean_email(self):
        """Validate that the email address is unique."""
        email = self.cleaned_data.get('email')

        if CustomUser.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                "An account with this email address already exists."
            )

        return email


class PublisherForm(forms.ModelForm):
    """Form for creating a publisher organisation."""

    class Meta:
        model = Publisher
        fields = ['name', 'description', 'website']


class PublisherStaffForm(forms.Form):
    """Form for assigning journalists and editors to a publisher."""

    journalists = forms.ModelMultipleChoiceField(
        queryset=CustomUser.objects.filter(
            role=CustomUser.Role.JOURNALIST
        ).order_by('username'),
        required=False,
        widget=forms.CheckboxSelectMultiple
    )

    editors = forms.ModelMultipleChoiceField(
        queryset=CustomUser.objects.filter(
            role=CustomUser.Role.EDITOR
        ).order_by('username'),
        required=False,
        widget=forms.CheckboxSelectMultiple
    )
