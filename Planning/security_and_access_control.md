Django News Application – Security and Access Control

1. Introduction

Security is an important part of the NewsHub application because it manages user accounts, publishing activities, editorial approvals and subscriber information.

The application uses Django authentication, role-based access control, permissions and REST API authentication to restrict access to functionality according to user roles.

Django's built-in security features are used wherever possible.

2. User Authentication

The application uses Django's authentication framework to manage user accounts and authentication.

Implemented authentication features include:

- User authentication and login.
- User logout.
- Password hashing.
- Password validation.
- Session-based authentication for website access.
- Password recovery through Django's built-in password reset functionality.
- Protection of authenticated views.

Passwords are not stored as plain text. Django's password hashing functionality protects user credentials.

Password reset links are configured to expire after two hours.

3. Custom User Model

The application uses a custom user model extending Django's `AbstractUser` model.

The custom user model includes a role field with the following choices:

- Reader
- Journalist
- Editor

Users are assigned to Django Groups according to their roles. Signals create the role groups and assign the relevant permissions.

The Reader role is the default role in the custom user model.

Publisher is treated as an organisation rather than a user role.

4. Role-Based Access Control

The application uses Django Groups, permissions and Django REST Framework permission classes to control access.

4.1 Reader Permissions

Readers can:

- View approved articles.
- View newsletters.
- Manage publisher subscriptions.
- Manage journalist subscriptions.
- Retrieve articles from subscribed publishers and journalists through the subscribed-articles API endpoint.

Readers cannot:

- Create articles.
- Edit or delete articles.
- Approve articles.
- Create or modify newsletters.

4.2 Journalist Permissions

Journalists can:

- Create articles.
- View their own articles, including articles awaiting approval.
- Update their own articles.
- Delete their own articles.
- Create newsletters.
- View and update their own newsletters.
- Associate approved articles with newsletters.

Journalists cannot:

- Approve articles.
- Modify another journalist's articles or newsletters.
- Access editor-only approval functionality.

4.3 Editor Permissions

Editors can:

- View articles.
- Review submitted articles.
- Approve articles.
- Update and delete articles.
- View and manage newsletters.
- Access editorial functionality.

Only authenticated editors are authorised to approve articles.

5. Publisher Access and Subscriptions

The Publisher model maintains relationships with journalists and editors through many-to-many relationships.

The custom user model also supports subscriptions to publishers and journalists.

Subscription information is used to determine which approved articles are returned through the subscribed-articles API endpoint.

Publisher and journalist subscriptions do not grant users additional administrative permissions.

Access to publisher-related functionality is controlled through application permissions.

6. Article Approval Security

Newly created articles have an approval status of `False` by default.

The application enforces the following rules:

1. Journalists can create and manage their own articles.
2. Journalists cannot approve articles.
3. Editors can review submitted articles.
4. Only authorised editors can approve articles.
5. Readers can only access approved articles.
6. Public article API listings exclude unapproved articles.
7. Journalists can view their own unapproved articles through the appropriate authenticated API access.

Article ownership and role permissions are checked on the server side rather than relying only on frontend restrictions.

After an editor approves an article, the application sends subscriber email notifications and makes an authenticated POST request to its internal approved-article API endpoint.

7. REST API Security

The application uses Django REST Framework to provide its RESTful API.

Token Authentication is configured for API access.

Security controls include:

- Authentication is required for protected API endpoints.
- Only journalists can create articles through the API.
- Editors can update and delete articles.
- Journalists can update and delete their own articles.
- Readers can retrieve approved articles.
- Readers can retrieve subscribed content through the subscribed-articles endpoint.
- Only editors can access the article approval endpoint.
- Serializers validate incoming data.
- Permission classes restrict access to protected operations.
- Appropriate HTTP responses are returned for unauthenticated and unauthorised requests.

Object-level permissions are used to prevent journalists from modifying another journalist's content.

API tokens and other credentials must remain confidential and must not be committed to public source code.

8. Password Recovery Security

The application uses Django's built-in password reset functionality.

The password recovery process includes:

- A password reset request using the registered email address.
- A secure password reset link.
- A time-limited reset token.
- Password confirmation.
- Django password validation.
- Confirmation after a successful password reset.

Password reset links are configured to expire after two hours.

9. Web Application Security

9.1 CSRF Protection

Django's CSRF protection is used for website forms to help prevent Cross-Site Request Forgery attacks.

9.2 SQL Injection Protection

The Django ORM is used for database operations, reducing the risk of SQL injection.

Raw SQL queries are avoided unless necessary and properly parameterised.

9.3 Cross-Site Scripting Protection

Django template auto-escaping helps protect against Cross-Site Scripting (XSS).

User-submitted content is rendered through Django templates.

9.4 Secure Configuration

Database credentials are stored in environment variables loaded from the project's `.env` file.

The `.env` file is excluded from GitHub through `.gitignore`.

Before publishing the project, the Django `SECRET_KEY` must also be moved out of the source code and stored securely in an environment variable. Any previously exposed secret should be replaced.

9.5 HTTPS and Secure Cookies

HTTPS and secure cookie settings are important for production deployment.

Production configuration should enable HTTPS, secure session cookies and secure CSRF cookies. These settings are deployment requirements rather than features of the current local development configuration.

9.6 Input Validation

Django forms, model validation and Django REST Framework serializers are used to validate submitted information before it is processed or stored.

10. Email and Internal API Security

The application sends email notifications after an article has been approved.

The approval workflow:

- Identifies relevant journalist and publisher subscribers.
- Sends article approval notifications.
- Makes an authenticated request to the internal approved-article API endpoint.
- Uses a request timeout to prevent the application from waiting indefinitely for an API response.

The current development email configuration uses Django's console email backend. A production email service will require securely configured email credentials.

The internal approval endpoint requires an authenticated editor request.

11. Database Security

MariaDB is used as the application's relational database.

Database security measures include:

- Database credentials stored outside the source code.
- A dedicated database user.
- Database privileges restricted to the application database.
- Foreign key relationships.
- Django ORM database operations.
- Local database backup and data migration files retained separately from public source code.

The application connects to MariaDB through the MySQL database backend.

12. Security Testing

Automated tests verify important security and access-control requirements.

The test suite includes checks that:

- Readers cannot create articles.
- Readers cannot approve articles.
- Journalists cannot approve articles.
- Journalists cannot modify another journalist's articles.
- Journalists can manage their own articles.
- Editors can approve and delete articles.
- Readers cannot access unapproved articles.
- Unauthenticated users cannot access protected newsletter endpoints.
- Readers cannot create newsletters.
- Journalists cannot modify another journalist's newsletters.
- Readers only retrieve articles from their subscribed publishers and journalists.

The application has successfully passed 26 automated tests against the MariaDB database configuration.

13. Conclusion

NewsHub uses Django authentication, role-based Groups and Permissions, server-side access checks and Django REST Framework authentication to protect its publishing functionality.

Article ownership checks and the editorial approval workflow help ensure that users can only perform actions permitted by their roles.

Automated tests verify important access-control rules and help maintain the security of the application as it develops.

Additional production security settings, including HTTPS, secure cookies and environment-based secret key configuration, must be completed before deployment.