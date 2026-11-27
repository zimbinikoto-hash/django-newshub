# NewsHub – Django News Application

 1. Project Overview

NewsHub is a web-based news publishing platform developed using Django and Django REST Framework. It allows readers to access approved news articles, journalists to create and manage their content, and editors to review and approve articles before publication.

The platform also provides a RESTful API for authorised access to news content.

 2. Key Features

- **Role-based access control:** Reader, Journalist and Editor roles.
- **Article management:** Journalists can create, update and manage their own articles.
- **Editorial workflow:** Editors review and approve submitted articles.
- **Reader subscriptions:** Readers can subscribe to publishers and independent journalists.
- **Newsletters:** Journalists and editors can create and manage newsletters.
- **Email notifications:** Subscribers receive email notifications when articles are approved.
- **REST API:** Access approved articles and subscribed content.
- **Token authentication:** API authentication using Django REST Framework tokens.

 3. Technologies Used

- Python
- Django 6.1.2
- Django REST Framework
- MariaDB
- MySQL Client
- HTML
- CSS
- Git and GitHub

 4. User Roles

| Role | Responsibilities |
|---|---|
| Reader | View approved articles and access subscribed content |
| Journalist | Create and manage own articles and newsletters |
| Editor | Review, approve and manage articles |

 5. Prerequisites

Before installing NewsHub, ensure that you have:

- Python 3.14 or a compatible version.
- Git installed.
- MariaDB Server installed and running.
- A terminal or command prompt.
- A code editor such as Visual Studio Code.

 6. Installation and Setup

 Step 1: Clone the repository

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

Open `.env` and replace the placeholder values:

```dotenv
DJANGO_SECRET_KEY=your-generated-django-secret-key
DB_PASSWORD=your-mariadb-database-user-password
```

Generate a new Django secret key using:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copy the generated value into `DJANGO_SECRET_KEY`.

**Important:** Never commit your actual `.env` file or share your database password or Django secret key. The `.env` file is excluded through `.gitignore`.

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

Use the same password you selected for `newshub_user` in the `DB_PASSWORD` setting in your `.env` file.

The database configuration is already defined in `news_app/settings.py`:

- Database engine: MySQL/MariaDB
- Database name: `newshub_db`
- Database user: `newshub_user`
- Host: `127.0.0.1`
- Port: `3306`

 Step 6: Run database migrations

Apply the Django migrations:

```bash
python manage.py migrate
```

 Step 7: Create an administrator account

Create a Django superuser:

```bash
python manage.py createsuperuser
```

Follow the prompts to configure the administrator account.

 Step 8: Start the development server

Run:

```bash
python manage.py runserver
```

Open the application in your browser:

http://127.0.0.1:8000/

The Django administration interface is available at:

http://127.0.0.1:8000/admin/

 7. Running Automated Tests

To execute the project's automated test suite, run:

```bash
python manage.py test
```

The tests cover application functionality, role-based permissions and access control.

 8. REST API

NewsHub provides REST API endpoints for accessing news content.

| Endpoint | Method | Description |
|---|---|---|
| `/api/articles/` | GET | Retrieve approved articles |
| `/api/articles/subscribed/` | GET | Retrieve articles from subscribed publishers and journalists |
| `/api/articles/<id>/` | GET | Retrieve an individual article |
| `/api/token/` | POST | Obtain an authentication token |

Authenticated users can access API functionality according to their assigned roles and permissions.

 9. Email Configuration

During development, NewsHub uses Django's console email backend. Email messages are displayed in the terminal rather than delivered to real email accounts.

 10. Security Notes

- Keep `.env` out of version control.
- Do not publish database passwords or Django secret keys.
- Use a unique secret key and strong database password.
- The included development settings (`DEBUG = True`) are intended for local development, not production deployment.
- Production deployment should use secure settings and restrict access to privileged roles.

## 11. Author

**Zimbini Koto**
