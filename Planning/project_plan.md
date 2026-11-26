Django News Application – Project Plan

1. Project Overview

The Django News Application is a web-based news publishing platform that allows readers to access approved news articles published by independent journalists and registered publishers.

The platform provides journalists with tools to create and manage articles and newsletters. Editors are responsible for reviewing and approving submitted articles before they become publicly available.

Readers can subscribe to publishers and independent journalists to receive relevant news content.

The application also provides a RESTful API that allows authenticated clients to retrieve approved news content and supports authorised content management operations.

The project is implemented using Django, Django REST Framework and MariaDB.

2. Project Objectives

The main objectives of the project are to:

- Develop a functional news publishing platform using Django.
- Implement custom user authentication and role-based access control.
- Allow readers to subscribe to publishers and independent journalists.
- Enable journalists to create and manage articles and newsletters.
- Allow editors to review and approve submitted articles.
- Notify relevant subscribers when articles are approved.
- Develop a RESTful API for retrieving and managing news content.
- Implement token-based API authentication.
- Implement automated testing to ensure application reliability.
- Use MariaDB as the application's database management system.
- Provide a user-friendly interface for accessing and managing news content.

3. Project Scope

The application supports three main user roles.

3.1 Reader

Readers can:

- Register and log in.
- View approved articles.
- View available newsletters.
- Subscribe to publishers.
- Subscribe to independent journalists.
- Retrieve content from their subscriptions through the API.

3.2 Journalist

Journalists can:

- Register and log in.
- Create, view, update and delete their own articles.
- Create and manage newsletters.
- Submit articles for editorial approval.
- Publish articles independently or through an associated publisher.
- Manage content associated with their publishing activities.

3.3 Editor

Editors can:

- Log in to the application.
- View submitted articles awaiting approval.
- Review and approve articles.
- Update and delete articles.
- Create, update and delete newsletters.
- Manage editorial content according to their assigned permissions.

3.4 Publisher

Publishers represent organisations that work with journalists and editors.

The application supports publishers that:

- Have multiple associated journalists.
- Have multiple associated editors.
- Are associated with articles created by their journalists.
- Allow readers to subscribe to their content.

Publishers are represented as database entities rather than separate login roles.

4. Functional Requirements

The application implements the following functional requirements:

1. Support user registration and authentication.
2. Implement a custom Django user model.
3. Assign users to appropriate Django groups based on their roles.
4. Implement permissions for Readers, Journalists and Editors.
5. Support publisher and journalist subscriptions.
6. Allow journalists to create and manage their own articles.
7. Allow journalists and editors to create and manage newsletters.
8. Require editorial approval before articles become publicly available.
9. Send email notifications to relevant subscribers after article approval.
10. Send a POST request to an internal REST API when an article is approved.
11. Provide REST API endpoints for retrieving and managing articles.
12. Provide an endpoint for retrieving subscribed articles.
13. Provide REST API endpoints for newsletters and publishers.
14. Implement token-based API authentication.
15. Provide serializers for Articles, Users, Newsletters and Publishers.
16. Implement automated tests for successful and unsuccessful API requests.
17. Use MariaDB for database storage.

5. Non-Functional Requirements

The application addresses the following non-functional requirements:

- Security: Protect user accounts and restrict access based on roles and permissions.
- Performance: Use efficient database queries and appropriate database relationships.
- Usability: Provide a simple, responsive and user-friendly interface.
- Maintainability: Use organised Django applications, reusable components and structured project documentation.
- Reliability: Implement error handling and automated testing.
- Scalability: Design the database to accommodate additional users, publishers and articles.
- Data integrity: Maintain valid relationships between users, publishers, articles and newsletters.

6. Technology Stack

| Component | Technology |
|---|---|
| Backend | Python and Django |
| Frontend | HTML and CSS |
| Database | MariaDB |
| Database Driver | mysqlclient |
| REST API | Django REST Framework |
| API Authentication | Django REST Framework Token Authentication |
| Email | Django Email Backend |
| Testing | Django Test Framework and REST Framework APIClient |
| Version Control | Git and GitHub |
| Development Environment | Visual Studio Code |

7. Implementation Strategy

The project was implemented in the following phases:

1. Planning and database design.
2. Django project and application setup.
3. Custom user model and role-based permissions.
4. Publisher, Article and Newsletter models.
5. Templates, views and user authentication.
6. Article approval and email notification functionality.
7. REST API development and authentication.
8. Automated testing of application functionality and API permissions.
9. MariaDB database configuration and migration from SQLite.
10. Transfer and verification of existing application records.
11. Final testing, interface improvements and documentation.
12. Preparation for GitHub submission.

8. Security and Error Handling

Security and error handling were incorporated throughout development.

The application implements:

- Role-based access control.
- Django authentication and password management.
- Protected website views and API endpoints.
- Token-based API authentication.
- Input validation and permission checks.
- Ownership checks for article and newsletter management.
- Appropriate error responses for unauthorised requests.
- Automated tests covering successful and unsuccessful requests.

Detailed security and access requirements are documented in `security_and_access_control.md`, while application error handling strategies are documented in `error_handling.md`.

9. Testing and Verification

The application was tested using Django's automated testing framework and Django REST Framework's APIClient.

The tests cover:

- Authentication and role-based access.
- Article retrieval and creation.
- Reader subscription filtering.
- Article approval and deletion.
- Newsletter creation, retrieval and management.
- Publisher retrieval.
- Email notification and internal API integration using mocking.
- Successful and unsuccessful API requests.

The final automated test suite completed successfully, with **26 tests passing** against the MariaDB configuration.

10. Database Migration

The application was initially developed using SQLite.

As part of the final implementation, the database was migrated to MariaDB.

The migration process included:

- Creating the MariaDB database.
- Configuring a dedicated database user.
- Updating Django database settings.
- Applying Django migrations.
- Exporting existing SQLite records.
- Importing the records into MariaDB.
- Verifying imported users, articles, publishers and newsletters.
- Confirming user role group assignments.
- Running the automated test suite against MariaDB.

The MariaDB connection and data transfer were successfully verified.

11. Expected Outcome

The completed Django News Application provides a functional platform for independent journalists and publishers to distribute approved news content to readers.

The project demonstrates practical knowledge of:

- Django web application development.
- Custom user models and role-based permissions.
- Relational database design and normalisation.
- MariaDB database management and migration.
- REST API development and token authentication.
- Email integration and internal API communication.
- Automated testing and error handling.
- Frontend development using HTML and CSS.
- Version control using Git and GitHub.

The application provides a foundation for future enhancements, including additional publishing organisations, journalists, subscribers and news distribution features.