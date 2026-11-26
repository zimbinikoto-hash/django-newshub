Django News Application – Error Handling and Recovery

1. Introduction

The Django News Application, branded as NewsHub, uses Django's built-in validation, exception handling and HTTP response mechanisms to handle errors across the application.

Errors may occur during authentication, article management, newsletter management, editorial approval, database operations, email delivery and REST API requests.

The application aims to provide appropriate feedback without exposing sensitive technical information to users.

2. User Registration Errors

The application uses Django's authentication and form validation mechanisms to handle registration errors.

Potential registration errors include:

- Duplicate usernames.
- Invalid email addresses.
- Missing required fields.
- Password validation failures.
- Password confirmation mismatches.
- Invalid or unauthorised role assignments.

The custom user model assigns Reader as the default role, helping prevent users from automatically receiving elevated privileges.

3. Login and Authentication Errors

The application handles authentication failures through Django's authentication framework.

Examples include:

- Incorrect usernames or passwords.
- Missing login credentials.
- Inactive user accounts.
- Unauthenticated access to protected pages.
- Invalid or expired password reset links.

Users receive appropriate authentication feedback without exposing sensitive account information.

4. Password Recovery Errors

The application uses Django's built-in password reset functionality.

The password recovery process accounts for:

- Invalid email input.
- Invalid or expired reset links.
- Password confirmation mismatches.
- Password validation failures.

Password reset links are configured to expire after two hours.

Django's password reset functionality provides the underlying validation and token handling.

5. Role and Permission Errors

The application uses Django permissions and Django REST Framework permission classes to restrict access.

Examples of unauthorised actions include:

- Readers attempting to create articles.
- Journalists attempting to approve articles.
- Journalists attempting to modify another journalist's content.
- Unauthenticated users attempting to access protected API endpoints.
- Readers attempting to create or modify newsletters.

The website and API use appropriate access-control responses. Unauthorised website access may result in a redirect, while API requests return appropriate HTTP error responses.

6. Article Management Errors

Article operations may encounter errors such as:

- Missing article titles.
- Missing article content.
- Invalid publisher references.
- Attempts to access non-existent articles.
- Unauthorised article modification.
- Attempts to modify articles belonging to another journalist.

Django model validation, forms and REST Framework serializers help validate submitted information.

The application also checks article ownership and user permissions before allowing protected operations.

7. Editorial Approval Errors

The editorial approval workflow includes checks to prevent unauthorised approval attempts.

Potential errors include:

- Attempts by readers to approve articles.
- Attempts by journalists to approve articles.
- Attempts to approve non-existent articles.
- Email notification failures.
- Internal API request failures.

The approval view checks editor permissions before processing an approval request.

Email notification and internal API request failures are handled separately from the database approval operation. This prevents a notification failure from automatically reversing an approval that has already been saved.

The internal API request uses a timeout and exception handling.

A persistent notification retry mechanism has not been implemented and can be considered as a future improvement.

8. Newsletter Management Errors

Newsletter operations may encounter errors such as:

- Missing newsletter titles.
- Invalid newsletter information.
- Invalid article references.
- Attempts to access non-existent newsletters.
- Unauthorised newsletter creation or modification.
- Attempts by journalists to modify another journalist's newsletter.

Django REST Framework serializers validate newsletter information and approved article associations.

Permission checks restrict newsletter operations according to user roles and ownership.

9. Publisher and Subscription Errors

Publisher and subscription operations may encounter errors such as:

- Invalid publisher references.
- Attempts to access non-existent publishers.
- Invalid subscription relationships.
- Unauthorised access to subscription functionality.

The application uses model relationships and application-level access checks to manage publisher and journalist subscriptions.

10. REST API Errors

The REST API uses Django REST Framework responses and HTTP status codes to communicate the outcome of requests.

| HTTP Status | Meaning | Example |
|---|---|---|
| 200 | OK | Successful article retrieval or update |
| 201 | Created | Article successfully created |
| 400 | Bad Request | Invalid submitted information |
| 401 | Unauthorized | Missing or invalid authentication credentials |
| 403 | Forbidden | User does not have permission |
| 404 | Not Found | Requested article does not exist |
| 405 | Method Not Allowed | Unsupported HTTP method |
| 500 | Internal Server Error | Unexpected server failure |

The API uses serializer validation and permission checks to handle invalid and unauthorised requests.

11. Database Errors

The application uses MariaDB through Django's database backend and ORM.

Potential database errors include:

- Database connection failures.
- Integrity constraint violations.
- Missing database records.
- Invalid database operations.
- Migration failures.

Django's database exceptions and ORM mechanisms provide the foundation for handling database errors.

Unexpected database failures should be logged and investigated. Database backups should be maintained to support recovery.

12. Email Notification Errors

Email notifications are sent after successful article approval.

Potential email errors include:

- Invalid recipient addresses.
- Email server connection failures.
- Authentication failures.
- Email server timeouts.
- Delivery failures.

Email failures are handled separately from the article approval operation so that an unsuccessful notification does not automatically undo a successfully saved approval.

The current development configuration uses Django's console email backend. A production email service will require appropriate configuration.

13. Internal API Integration Errors

After article approval, the application sends an authenticated POST request to its internal approved-article API endpoint.

Potential integration errors include:

- Connection failures.
- Request timeouts.
- Authentication failures.
- Server errors.
- Unexpected responses.

The approval workflow uses a request timeout and exception handling to prevent integration failures from indefinitely interrupting the application.

The integration is covered by automated tests using mocked requests.

A persistent retry and monitoring mechanism can be added as a future improvement.

14. User-Friendly Error Messages

The application aims to provide understandable feedback when an operation fails.

Examples include:

- "Your username or password is incorrect."
- "Please complete all required fields."
- "You do not have permission to perform this action."
- "The requested article could not be found."
- "Your password reset link has expired."

Technical error details should not be exposed to ordinary users.

15. Logging and Monitoring

Application errors should be recorded to assist with debugging and maintenance.

Important events to monitor include:

- Authentication failures.
- Permission-denied responses.
- Article approval operations.
- Database errors.
- Email notification failures.
- Internal API integration failures.
- Unexpected application exceptions.

Logging configuration and production monitoring can be expanded before deployment.

Passwords, authentication tokens and private credentials must never be included in logs.

16. Error Handling Testing

The automated test suite verifies important successful and unsuccessful application operations.

Testing includes:

- Readers being prevented from creating articles.
- Readers being prevented from approving articles.
- Journalists being prevented from approving articles.
- Journalists being prevented from modifying another journalist's articles.
- Readers being prevented from accessing unapproved articles.
- Unauthenticated users being prevented from accessing protected newsletter endpoints.
- Invalid role-based operations being rejected.
- Email and internal API approval integrations being mocked during testing.

The application has successfully passed 26 automated tests against MariaDB.

Additional tests for database failures, invalid tokens and email delivery failures can be added to expand error-handling coverage.

7. Conclusion

NewsHub uses Django validation, exception handling, authentication and permission controls to manage errors throughout the application.

Django REST Framework provides structured API responses, while the approval workflow handles email and internal API integration failures separately from article approval.

Automated tests verify important access-control and application workflows. Further improvements, including persistent notification retries, expanded logging and production monitoring, can strengthen the application's reliability.