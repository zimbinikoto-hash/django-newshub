# NewsHub - Django News Application

## 1. Project Overview

NewsHub is a web-based news publishing platform developed using Django and Django REST Framework. It allows readers to access approved news articles, journalists to create and manage their content, editors to review and approve articles, and publishers to manage their publishing activities.

The platform also provides a RESTful API for authorised access to news content.

## 2. Key Features

- **Role-based access control:** Reader, Journalist, Editor and Publisher roles.
- **Article management:** Journalists can create, update and manage their own articles.
- **Editorial workflow:** Editors review and approve submitted articles.
- **Publisher management:** Publishers can manage publisher information and assigned journalists and editors.
- **Reader subscriptions:** Readers can subscribe to publishers and independent journalists.
- **Newsletters:** Journalists and editors can create and manage newsletters.
- **Email notifications:** Subscribers receive email notifications when articles are approved.
- **REST API:** Access approved articles and subscribed content.
- **Token authentication:** API authentication using Django REST Framework tokens.

## 3. Technologies Used

- Python 3.14
- Django 6.1.2
- Django REST Framework 3.18.3
- MariaDB
- MySQL Client
- python-dotenv
- HTML and CSS
- Docker and Docker Compose
- Sphinx
- Git and GitHub

## 4. User Roles

| Role | Responsibilities |
|---|---|
| Reader | View approved articles and access subscribed content |
| Journalist | Create and manage own articles and newsletters |
| Editor | Review, approve and manage articles |
| Publisher | Manage publisher information and assigned journalists and editors |

## 5. Prerequisites

### For local installation

- Python 3.14 or a compatible version.
- Git installed.
- MariaDB Server installed and running.
- A terminal or command prompt.
- A code editor such as Visual Studio Code.

### For Docker installation

- Docker Desktop installed and running.
- Docker Compose available.

## 6. Installation and Setup Using Python Virtual Environment

### Step 1: Clone the repository

Open a terminal and run:

```bash
git clone https://github.com/zimbinikoto-hash/django-newshub.git
```

Navigate into the project directory:

```bash
cd django-newshub
```

### Step 2: Create a virtual environment

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

On macOS or Linux:

```bash
source venv/bin/activate
```

### Step 3: Install dependencies

Upgrade pip:

```bash
python -m pip install --upgrade pip
```

Install the project requirements:

```bash
pip install -r requirements.txt
```

### Step 4: Configure environment variables

Create your local environment file by copying the example template.

On Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

On macOS or Linux:

```bash
cp .env.example .env
```

Open `.env` and configure the environment variables:

```dotenv
DJANGO_SECRET_KEY=your-generated-django-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=newshub_db
DB_USER=newshub_user
DB_PASSWORD=your-mariadb-database-user-password
DB_HOST=127.0.0.1
DB_PORT=3306

EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
EMAIL_HOST=smtp.example.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@example.com
EMAIL_HOST_PASSWORD=your-email-app-password
DEFAULT_FROM_EMAIL=your-email@example.com
```

Generate a new Django secret key using:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copy the generated value into `DJANGO_SECRET_KEY`.

The database name, username and password must match your MariaDB configuration.

**Important:** Never commit your actual `.env` file or share your database password, email credentials or Django secret key.

### Step 5: Create the MariaDB database and user

Start MariaDB and log in using an account with database administration privileges:

```bash
mariadb -u root -p
```

Create the database:

```sql
CREATE DATABASE newshub_db
CHARACTER SET utf8mb4
COLLATE utf8mb4_unicode_ci;
```

Create the application database user. Replace the example password with a strong password of your choice:

```sql
CREATE USER 'newshub_user'@'localhost'
IDENTIFIED BY 'ChooseYourOwnStrongPassword';
```

Grant the required database privileges:

```sql
GRANT ALL PRIVILEGES ON newshub_db.*
TO 'newshub_user'@'localhost';

FLUSH PRIVILEGES;
```

Exit MariaDB:

```sql
EXIT;
```

Use the same database name, username and password in your `.env` file. Ensure the MariaDB account host matches your database connection configuration.

The database configuration is managed through environment variables in `news_app/settings.py`:

- Database name: `DB_NAME`
- Database user: `DB_USER`
- Database password: `DB_PASSWORD`
- Database host: `DB_HOST`
- Database port: `DB_PORT`

### Step 6: Run database migrations

Apply the Django migrations:

```bash
python manage.py migrate
```

### Step 7: Create an administrator account

Create a Django superuser:

```bash
python manage.py createsuperuser
```

Follow the prompts to configure the administrator account.

### Step 8: Start the development server

Run:

```bash
python manage.py runserver
```

Open the application in your browser:

http://127.0.0.1:8000/

The Django administration interface is available at:

http://127.0.0.1:8000/admin/

## 7. Running NewsHub with Docker

NewsHub can also be run using Docker and Docker Compose. This allows the application and MariaDB database to run in separate containers without requiring a local MariaDB installation.

### Step 1: Create the Docker environment file

Copy the example environment file:

**Windows PowerShell:**

```powershell
Copy-Item .env.example .env.docker
```

Open `.env.docker` and configure the following values:

```dotenv
DJANGO_SECRET_KEY=your-generated-django-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=newshub_db
DB_USER=newshub_user
DB_PASSWORD=your-database-password
DB_ROOT_PASSWORD=your-database-root-password
```

Generate a Django secret key using the command in section 6. Choose strong, separate passwords for the database user and database root account.

**Important:** Keep `.env.docker` private. Never commit it to GitHub.

### Step 2: Build and start the containers

Run:

```bash
docker compose --env-file .env.docker up --build
```

Docker Compose builds the NewsHub image, starts the MariaDB database, waits for the database to become healthy, and applies Django database migrations.

### Step 3: Access NewsHub

Open the following address in your browser:

http://localhost:8000/

### Step 4: Stop the containers

Press `Ctrl + C` in the terminal, then run:

```bash
docker compose --env-file .env.docker down
```

The MariaDB data is stored in a Docker volume and is preserved when the containers are stopped and removed.

## 8. Running Automated Tests

To execute the project's automated test suite, run:

```bash
python manage.py test
```

The tests cover application functionality, role-based permissions and access control.

## 9. REST API

NewsHub provides REST API endpoints for accessing news content.

| Endpoint | Method | Description |
|---|---|---|
| `/api/articles/` | GET | Retrieve approved articles |
| `/api/articles/subscribed/` | GET | Retrieve articles from subscribed publishers and journalists |
| `/api/articles/<id>/` | GET | Retrieve an individual article |
| `/api/token/` | POST | Obtain an authentication token |
| `/api/newsletters/` | GET | Retrieve newsletters |
| `/api/publishers/` | GET | Retrieve publishers |
| `/api/approved/` | POST | Process article approval notifications |

Authenticated users can access API functionality according to their assigned roles and permissions.

## 10. Email Configuration

NewsHub uses Django's email functionality to send subscription and article notification emails to users.

### Development Email Configuration

By default, NewsHub uses Django's console email backend during local development:

```dotenv
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend
```

With this configuration, email messages are displayed in the terminal rather than delivered to real email accounts.

This allows developers to test email functionality without requiring an SMTP server.

### Production Email Configuration

When deploying NewsHub to a live production environment, the email backend can be changed to Django's SMTP email backend.

An SMTP service or email provider is required to deliver real emails.

Update the email environment variables in your production environment:

```dotenv
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.example.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@example.com
EMAIL_HOST_PASSWORD=your-email-app-password
DEFAULT_FROM_EMAIL=your-email@example.com
```

Replace the example SMTP details with the credentials and server settings provided by your email service provider.

| Variable | Description |
|---|---|
| `EMAIL_BACKEND` | Selects Django's email delivery backend |
| `EMAIL_HOST` | SMTP server address supplied by the email provider |
| `EMAIL_PORT` | SMTP server port, commonly 587 for TLS |
| `EMAIL_USE_TLS` | Enables TLS encryption for the SMTP connection |
| `EMAIL_HOST_USER` | SMTP account username or email address |
| `EMAIL_HOST_PASSWORD` | SMTP account password or application password |
| `DEFAULT_FROM_EMAIL` | Email address displayed as the sender |

**Important production considerations:**

- Obtain SMTP credentials from your chosen email service provider.
- Use an application password where required by the provider.
- Store SMTP credentials securely as environment variables on your hosting platform.
- Never commit real email credentials to GitHub.
- Set `DEBUG=False` and configure `ALLOWED_HOSTS` appropriately when deploying to production.
- Verify that your email provider permits outgoing SMTP connections.

## 11. Project Documentation

NewsHub includes technical documentation generated using Sphinx.

The documentation source files are located in:

`docs/source/`

The generated HTML documentation is stored in:

`docs/build/`

To view the documentation, open:

`docs/build/index.html`

The documentation covers the project overview, application modules, models, views, forms and API functionality.

## 12. Security Notes

- Keep `.env` and `.env.docker` out of version control.
- Do not publish database passwords, SMTP credentials or Django secret keys.
- Use a unique secret key and strong database passwords.
- The included development settings (`DEBUG=True`) are intended for local development, not production deployment.
- Production deployment should use secure settings and restrict access to privileged roles.

## 13. Author

Zimbini Koto