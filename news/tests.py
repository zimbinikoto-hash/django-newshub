"""
Test cases for the NewsHub application.

Verifies REST API functionality, user permissions, article and
newsletter operations, subscriptions, and article approvals.
"""
from unittest.mock import patch

from rest_framework.test import APITestCase

from .models import CustomUser, Article, Newsletter, Publisher


class ArticleAPITests(APITestCase):
    """Test API access and permissions for different user roles."""

    def setUp(self):
        """Create reader, journalist and editor users for API tests."""
        self.reader = CustomUser.objects.create_user(
            username='test_reader',
            password='testpass123',
            role=CustomUser.Role.READER
        )

        self.journalist = CustomUser.objects.create_user(
            username='test_journalist',
            password='testpass123',
            role=CustomUser.Role.JOURNALIST
        )

        self.editor = CustomUser.objects.create_user(
            username='test_editor',
            password='testpass123',
            role=CustomUser.Role.EDITOR
        )

    def test_api_returns_approved_articles(self):
        """Return only approved articles through the API."""
        Article.objects.create(
            title='Test Approved Article',
            content='This article has been approved.',
            author=self.journalist,
            approved=True
        )

        response = self.client.get('/api/articles/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Approved Article')

    def test_journalist_can_create_article(self):
        """Allow journalists to create articles."""
        self.client.force_authenticate(user=self.journalist)

        response = self.client.post(
            '/api/articles/',
            {
                'title': 'Journalist Test Article',
                'content': 'This article was created through the API.'
            },
            format='json'
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(
            Article.objects.get(title='Journalist Test Article').author,
            self.journalist
        )

    def test_reader_cannot_create_article(self):
        """Prevent readers from creating articles."""
        self.client.force_authenticate(user=self.reader)

        response = self.client.post(
            '/api/articles/',
            {
                'title': 'Reader Test Article',
                'content': 'A reader should not create articles.'
            },
            format='json'
        )

        self.assertEqual(response.status_code, 403)

    @patch('news.views.requests.post')
    @patch('news.views.send_article_approval_email')
    def test_editor_can_approve_article(self, mock_email, mock_api):
        """Allow assigned editors to approve articles and trigger
        notifications."""
        publisher = Publisher.objects.create(
            name='Test Publisher'
        )
        publisher.editors.add(self.editor)
        publisher.journalists.add(self.journalist)

        article = Article.objects.create(
            title='Article Awaiting Approval',
            content='Testing editor approval.',
            author=self.journalist,
            publisher=publisher,
            approved=False
        )

        self.client.force_login(self.editor)

        response = self.client.post(
            f'/article/{article.id}/approve/'
        )

        article.refresh_from_db()

        self.assertEqual(response.status_code, 302)
        self.assertTrue(article.approved)
        mock_email.assert_called_once()
        mock_api.assert_called_once()

    def test_reader_cannot_approve_article(self):
        """Prevent readers from approving articles."""
        article = Article.objects.create(
            title='Reader Approval Test',
            content='A reader should not approve this article.',
            author=self.journalist,
            approved=False
        )

        self.client.force_login(self.reader)

        response = self.client.post(
            f'/article/{article.id}/approve/'
        )

        article.refresh_from_db()

        self.assertEqual(response.status_code, 403)
        self.assertFalse(article.approved)

    def test_journalist_cannot_approve_article(self):
        """Prevent journalists from approving articles."""
        article = Article.objects.create(
            title='Journalist Approval Test',
            content='A journalist should not approve this article.',
            author=self.journalist,
            approved=False
        )

        self.client.force_login(self.journalist)

        response = self.client.post(
            f'/article/{article.id}/approve/'
        )

        article.refresh_from_db()

        self.assertEqual(response.status_code, 403)
        self.assertFalse(article.approved)

    def test_reader_can_view_subscribed_articles(self):
        """Return articles from sources the reader follows."""
        self.reader.subscribed_journalists.add(self.journalist)

        other_journalist = CustomUser.objects.create_user(
            username='other_journalist',
            password='testpass123',
            role=CustomUser.Role.JOURNALIST
        )

        subscribed_publisher = Publisher.objects.create(
            name='Subscribed Publisher'
        )

        other_publisher = Publisher.objects.create(
            name='Unsubscribed Publisher'
        )

        self.reader.subscribed_publishers.add(subscribed_publisher)

        Article.objects.create(
            title='Followed Journalist Article',
            content='From a followed journalist.',
            author=self.journalist,
            approved=True
        )

        Article.objects.create(
            title='Unfollowed Journalist Article',
            content='From an unfollowed journalist.',
            author=other_journalist,
            approved=True
        )

        Article.objects.create(
            title='Subscribed Publisher Article',
            content='From a subscribed publisher.',
            author=other_journalist,
            publisher=subscribed_publisher,
            approved=True
        )

        Article.objects.create(
            title='Unsubscribed Publisher Article',
            content='From an unsubscribed publisher.',
            author=other_journalist,
            publisher=other_publisher,
            approved=True
        )

        self.client.force_authenticate(user=self.reader)

        response = self.client.get('/api/articles/subscribed/')

        self.assertEqual(response.status_code, 200)

        self.assertContains(response, 'Followed Journalist Article')
        self.assertContains(response, 'Subscribed Publisher Article')

        self.assertNotContains(response, 'Unfollowed Journalist Article')
        self.assertNotContains(response, 'Unsubscribed Publisher Article')

    def test_editor_can_delete_article(self):
        """Allow editors to delete articles from assigned publishers."""
        publisher = Publisher.objects.create(
            name='Test Publisher'
        )
        publisher.editors.add(self.editor)

        article = Article.objects.create(
            title='Article to Delete',
            content='Testing editor deletion.',
            author=self.journalist,
            publisher=publisher,
            approved=True
        )

        self.client.force_authenticate(user=self.editor)

        response = self.client.delete(
            f'/api/articles/{article.id}/'
        )

        self.assertEqual(response.status_code, 204)
        self.assertFalse(
            Article.objects.filter(id=article.id).exists()
        )

    def test_authenticated_user_can_view_newsletters(self):
        """Allow authenticated users to view newsletters."""
        Newsletter.objects.create(
            title='Test Newsletter',
            description='A newsletter for testing.',
            author=self.journalist
        )

        self.client.force_authenticate(user=self.reader)

        response = self.client.get('/api/newsletters/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Test Newsletter')

    def test_anonymous_user_cannot_view_newsletters(self):
        """Prevent anonymous users from viewing newsletters."""
        response = self.client.get('/api/newsletters/')

        self.assertEqual(response.status_code, 401)

    def test_editor_cannot_create_article(self):
        """Prevent editors from creating articles through the API."""
        self.client.force_authenticate(user=self.editor)

        response = self.client.post(
            '/api/articles/',
            {
                'title': 'Editor Test Article',
                'content': 'An editor should not create articles here.'
            },
            format='json'
        )

        self.assertEqual(response.status_code, 403)

    def test_journalist_cannot_delete_another_journalists_article(self):
        """Prevent journalists from deleting another journalist's article."""
        other_journalist = CustomUser.objects.create_user(
            username='another_journalist',
            password='testpass123',
            role=CustomUser.Role.JOURNALIST
        )

        article = Article.objects.create(
            title='Another Journalist Article',
            content='This belongs to someone else.',
            author=other_journalist,
            approved=True
        )

        self.client.force_authenticate(user=self.journalist)

        response = self.client.delete(
            f'/api/articles/{article.id}/'
        )

        self.assertEqual(response.status_code, 404)
        self.assertTrue(
            Article.objects.filter(id=article.id).exists()
        )

    def test_reader_cannot_delete_article(self):
        """Prevent readers from deleting articles."""
        article = Article.objects.create(
            title='Reader Delete Test',
            content='A reader should not delete this article.',
            author=self.journalist,
            approved=True
        )

        self.client.force_authenticate(user=self.reader)

        response = self.client.delete(
            f'/api/articles/{article.id}/'
        )

        self.assertEqual(response.status_code, 403)
        self.assertTrue(
            Article.objects.filter(id=article.id).exists()
        )

    def test_editor_can_update_article(self):
        """Allow editors to update articles from assigned publishers."""
        publisher = Publisher.objects.create(
            name='Test Publisher'
        )
        publisher.editors.add(self.editor)

        article = Article.objects.create(
            title='Original Article Title',
            content='Original content.',
            author=self.journalist,
            publisher=publisher,
            approved=True
        )

        self.client.force_authenticate(user=self.editor)

        response = self.client.patch(
            f'/api/articles/{article.id}/',
            {
                'title': 'Updated Article Title'
            },
            format='json'
        )

        article.refresh_from_db()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(article.title, 'Updated Article Title')

    def test_journalist_can_update_own_article(self):
        """Allow journalists to update their own articles."""
        article = Article.objects.create(
            title='My Original Article',
            content='Original content.',
            author=self.journalist,
            approved=True
        )

        self.client.force_authenticate(user=self.journalist)

        response = self.client.patch(
            f'/api/articles/{article.id}/',
            {'title': 'My Updated Article'},
            format='json'
        )

        article.refresh_from_db()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(article.title, 'My Updated Article')

    def test_journalist_can_create_newsletter(self):
        """Allow journalists to create newsletters."""
        self.client.force_authenticate(user=self.journalist)

        response = self.client.post(
            '/api/newsletters/',
            {
                'title': 'Journalist Newsletter',
                'description': 'A newsletter created by a journalist.'
            },
            format='json'
        )

        self.assertEqual(response.status_code, 201)

        newsletter = Newsletter.objects.get(
            title='Journalist Newsletter'
        )

        self.assertEqual(newsletter.author, self.journalist)

    def test_editor_can_create_newsletter(self):
        """Allow editors to create newsletters."""
        self.client.force_authenticate(user=self.editor)

        response = self.client.post(
            '/api/newsletters/',
            {
                'title': 'Editor Newsletter',
                'description': 'A newsletter created by an editor.'
            },
            format='json'
        )

        self.assertEqual(response.status_code, 201)

        newsletter = Newsletter.objects.get(
            title='Editor Newsletter'
        )

        self.assertEqual(newsletter.author, self.editor)

    def test_editor_can_update_newsletter(self):
        """Allow editors to update newsletters."""
        newsletter = Newsletter.objects.create(
            title='Original Newsletter',
            description='Original description.',
            author=self.journalist
        )

        self.client.force_authenticate(user=self.editor)

        response = self.client.patch(
            f'/api/newsletters/{newsletter.id}/',
            {'title': 'Updated Newsletter'},
            format='json'
        )

        newsletter.refresh_from_db()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(newsletter.title, 'Updated Newsletter')

    def test_journalist_can_update_own_newsletter(self):
        """Allow journalists to update their own newsletters."""
        newsletter = Newsletter.objects.create(
            title='My Newsletter',
            description='Original description.',
            author=self.journalist
        )

        self.client.force_authenticate(user=self.journalist)

        response = self.client.patch(
            f'/api/newsletters/{newsletter.id}/',
            {'title': 'My Updated Newsletter'},
            format='json'
        )

        newsletter.refresh_from_db()

        self.assertEqual(response.status_code, 200)
        self.assertEqual(newsletter.title, 'My Updated Newsletter')

    def test_reader_cannot_create_newsletter(self):
        """Prevent readers from creating newsletters."""
        self.client.force_authenticate(user=self.reader)

        response = self.client.post(
            '/api/newsletters/',
            {
                'title': 'Reader Newsletter',
                'description': 'A reader should not create newsletters.'
            },
            format='json'
        )

        self.assertEqual(response.status_code, 403)
        self.assertFalse(
            Newsletter.objects.filter(title='Reader Newsletter').exists()
        )

    def test_journalist_cannot_update_another_journalists_newsletter(self):
        """Prevent journalists from updating another
        journalist's newsletter."""
        other_journalist = CustomUser.objects.create_user(
            username='newsletter_journalist',
            password='testpass123',
            role=CustomUser.Role.JOURNALIST
        )

        newsletter = Newsletter.objects.create(
            title='Another Journalist Newsletter',
            description='Original description.',
            author=other_journalist
        )

        self.client.force_authenticate(user=self.journalist)

        response = self.client.patch(
            f'/api/newsletters/{newsletter.id}/',
            {'title': 'Unauthorized Update'},
            format='json'
        )

        newsletter.refresh_from_db()

        self.assertEqual(response.status_code, 403)
        self.assertEqual(
            newsletter.title,
            'Another Journalist Newsletter'
        )

    def test_authenticated_user_can_view_publishers(self):
        """Allow authenticated users to view publishers."""
        Publisher.objects.create(
            name='Jongwa News',
            description='A news publisher for testing.',
            website='https://example.com'
        )

        self.client.force_authenticate(user=self.reader)

        response = self.client.get('/api/publishers/')

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Jongwa News')

    def test_journalist_can_create_newsletter_with_articles(self):
        """Allow journalists to create newsletters
        containing approved articles."""
        article = Article.objects.create(
            title='Test News',
            content='Test article content.',
            author=self.journalist,
            approved=True
        )

        self.client.force_authenticate(user=self.journalist)

        response = self.client.post(
            '/api/newsletters/',
            {
                'title': 'Weekly News',
                'description': 'Weekly news summary.',
                'articles': [article.id],
            },
            format='json'
        )

        self.assertEqual(response.status_code, 201)
        self.assertEqual(
            response.data['articles'],
            [article.id]
        )

    def test_journalist_can_view_own_unapproved_article(self):
        """Allow journalists to view their own unapproved articles."""
        article = Article.objects.create(
            title='Pending News',
            content='Awaiting editor approval.',
            author=self.journalist,
            approved=False
        )

        self.client.force_authenticate(user=self.journalist)

        response = self.client.get(
            f'/api/articles/{article.id}/'
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.data['title'], 'Pending News')

    def test_reader_cannot_view_unapproved_article(self):
        """Prevent readers from viewing unapproved articles."""
        article = Article.objects.create(
            title='Pending News',
            content='Awaiting editor approval.',
            author=self.journalist,
            approved=False
        )

        self.client.force_authenticate(user=self.reader)

        response = self.client.get(
            f'/api/articles/{article.id}/'
        )

        self.assertEqual(response.status_code, 404)

    def test_journalist_can_delete_own_article(self):
        """Allow journalists to delete their own articles."""
        article = Article.objects.create(
            title='My News',
            content='Article written by journalist.',
            author=self.journalist,
            approved=False
        )

        self.client.force_authenticate(user=self.journalist)

        response = self.client.delete(
            f'/api/articles/{article.id}/'
        )

        self.assertEqual(response.status_code, 204)
        self.assertFalse(
            Article.objects.filter(id=article.id).exists()
        )
