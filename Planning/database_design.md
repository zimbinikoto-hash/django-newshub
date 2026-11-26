# Django News Application – Database Design

1. Introduction

The Django News Application uses MariaDB as its relational database management system.

The database stores information about users, publishers, articles, newsletters and subscriptions.

The database follows relational database design principles and normalisation to reduce unnecessary data duplication, maintain data integrity and establish clear relationships between entities.

Django's built-in authentication system is extended through a custom user model based on `AbstractUser`.

2. Database Entities

The application contains the following main entities:

1. CustomUser
2. Publisher
3. Article
4. Newsletter
5. Django Group
6. Django Permission

Django also generates intermediary tables to manage many-to-many relationships.

3. Table Structures

3.1 CustomUser Table

The CustomUser table stores user account information and role assignments.

| Field | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
| username | Varchar | Unique username |
| email | Varchar | User email address |
| password | Varchar | Hashed password |
| first_name | Varchar | User's first name |
| last_name | Varchar | User's surname |
| role | Varchar | Reader, Journalist or Editor |
| is_active | Boolean | Account activation status |
| is_staff | Boolean | Staff access status |
| date_joined | DateTime | Account creation date |

Relationships:

- A reader can subscribe to multiple publishers.
- A reader can subscribe to multiple journalists.
- A journalist can author multiple articles.
- A journalist or editor can create multiple newsletters.
- Users belong to Django Groups according to their assigned roles.

The following many-to-many relationships are implemented:

- `subscribed_publishers`
- `subscribed_journalists`

These relationships support reader subscriptions. Application-level permissions control which users can manage subscriptions.

3.2 Publisher Table

The Publisher table stores information about publishing organisations.

| Field | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
| name | Varchar | Unique publisher name |
| description | Text | Publisher description |
| website | Varchar | Publisher website |
| created_at | DateTime | Record creation date |

Relationships:

- A publisher can have multiple journalists.
- A publisher can have multiple editors.
- A publisher can have multiple articles.
- Multiple readers can subscribe to a publisher.

The relationships with journalists and editors use many-to-many relationships with the CustomUser table.

3.3 Article Table

The Article table stores news articles created by journalists.

| Field | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
| title | Varchar | Article title |
| content | Text | Article content |
| author_id | Foreign Key | User responsible for the article |
| publisher_id | Foreign Key | Associated publisher, nullable |
| created_at | DateTime | Article creation date |
| approved | Boolean | Editorial approval status |

Relationships:

- Each article has one author.
- An article may belong to one publisher.
- A journalist can create multiple articles.
- A publisher can publish multiple articles.
- An article can belong to multiple newsletters.

The nullable publisher foreign key supports independent journalists who publish without an associated publisher.

The article author remains identifiable for both independent and publisher-associated articles.

3.4 Newsletter Table

The Newsletter table stores curated collections of news articles.

| Field | Data Type | Description |
|---|---|---|
| id | Integer | Primary key |
| title | Varchar | Newsletter title |
| description | Text | Newsletter description; optional |
| author_id | Foreign Key | User who created the newsletter |
| created_at | DateTime | Record creation date |

**Relationships:**

- A journalist or editor can create multiple newsletters.
- A newsletter can contain multiple articles.
- An article can appear in multiple newsletters.

A many-to-many relationship is implemented between Newsletter and Article.

Journalists and editors can create and manage newsletters according to their assigned permissions.

4. Database Relationships

4.1 User and Publisher

A publisher can have multiple journalists and editors.

A journalist or editor may also be associated with more than one publisher.

This is implemented using many-to-many relationships.

 4.2 Reader and Publisher

Readers can subscribe to multiple publishers.

A publisher can have multiple readers subscribed to its content.

This is implemented using a many-to-many relationship.

 4.3 Reader and Journalist

Readers can subscribe to multiple independent journalists.

A journalist can have multiple readers subscribed to their content.

This is implemented using a many-to-many relationship.

 4.4 Journalist and Article

One journalist can create multiple articles.

Each article has one author.

This is implemented using a foreign key relationship.

4.5 Publisher and Article

One publisher can be associated with multiple articles.

Each article can belong to one publisher or be published independently.

This is implemented using a nullable foreign key.

4.6 Journalist and Newsletter

A journalist can create multiple newsletters. Editors are also permitted to create newsletters.

Each newsletter has one original author.

This is implemented using a foreign key relationship to CustomUser.

4.7 Newsletter and Article

A newsletter can contain multiple articles, and an article can appear in multiple newsletters.

This is implemented using a many-to-many relationship.

 5. Database Relationship Summary

| Relationship | Type |
|---|---|
| Publisher – Journalist | Many-to-Many |
| Publisher – Editor | Many-to-Many |
| Reader – Publisher | Many-to-Many |
| Reader – Journalist | Many-to-Many |
| Journalist – Article | One-to-Many |
| Publisher – Article | One-to-Many |
| User – Newsletter | One-to-Many |
| Newsletter – Article | Many-to-Many |
| User – Group | Many-to-Many |

 6. Database Normalisation

The database follows the principles of relational database normalisation.

 First Normal Form (1NF)

Each table contains atomic values, and each record has a unique primary key.

For example, publisher names and journalist information are not stored as comma-separated values in a single field.

## Second Normal Form (2NF)

The database satisfies 1NF and ensures that non-key attributes depend on the entire primary key.

Many-to-many relationships use separate intermediary tables generated by Django.

### Third Normal Form (3NF)

The database satisfies 2NF and avoids unnecessary transitive dependencies.

For example:

- Publisher information is stored in the Publisher table rather than duplicated in every article.
- User account information is stored in CustomUser.
- Article information is stored independently of newsletter information.
- Subscription relationships are stored separately from user and publisher records.

This design reduces unnecessary duplication and improves data consistency.

7. Data Integrity and Constraints

The following constraints and validation rules are implemented:

1. Usernames must be unique.
2. Email addresses use Django's email field validation.
3. Article titles and content are required.
4. Every article must have an author.
5. Publisher information is optional for independent journalists.
6. Newsletter titles are required, while descriptions are optional.
7. Newsletter authorship and management are controlled through application permissions.
8. Only approved articles are available to readers through the public article endpoints.
9. Foreign key relationships maintain referential integrity.
10. Users have defined role choices: Reader, Journalist or Editor.
11. Only authorised users can manage articles and newsletters.
12. Reader subscription management is restricted through application-level access controls.

Django model fields, database relationships, authentication and application-level permission checks work together to maintain data integrity and enforce access restrictions.

8. Database Indexing

Django automatically creates indexes for foreign key fields unless configured otherwise.

These include relationships such as:

- Article author.
- Article publisher.
- Newsletter author.

Additional indexes can be introduced for frequently queried fields, such as article approval status, creation date and title, if future performance requirements justify them.

9. Django Implementation

The database is implemented using Django ORM models.

The custom user model inherits from `AbstractUser`.

ForeignKey relationships represent one-to-many relationships, while ManyToManyField relationships represent many-to-many relationships.

Django migrations are used to create and update database tables.

MariaDB is configured as the application's database backend using the Django MySQL database engine and the `mysqlclient` driver.

Environment variables are used to keep database credentials outside the application settings file.

The migration from SQLite to MariaDB was completed, and existing application records were transferred successfully.

The database connection and imported records were verified, and the automated test suite passed against the MariaDB configuration.

10. Conclusion

The database design provides a structured foundation for the Django News Application.

The use of normalisation, primary keys, foreign keys and many-to-many relationships helps maintain consistency and supports the application's functional requirements.

The implementation in MariaDB supports the management of users, publishers, articles, newsletters and subscriptions.

The design also provides a foundation for future enhancements, including additional publishers, journalists, newsletters and subscribers.