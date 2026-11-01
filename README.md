# CyberLab Ethiopia — Python Django Platform

CyberLab Ethiopia is an interactive, university-focused cybersecurity learning platform designed for Ethiopian computer science, software engineering, and information systems students.

---

## Technology Stack

* **Backend Framework:** Python 3.13, Django 4.2 LTS, Django REST Framework
* **Database:** MySQL / MariaDB (via PyMySQL)
* **Frontend:** HTML5, CSS3, Bootstrap 5, JavaScript (Vanilla ES6)
* **Authentication:** Django built-in auth system with Custom User model (`AbstractUser`) & RBAC (Students and Administrators)
* **Environment Management:** Python Virtualenv (`venv`), `python-dotenv`

---

## Project Structure

```text
CyberLab-Ethiopia/
├── backend/
│   ├── config/             # Settings, root URLs, WSGI/ASGI
│   ├── accounts/           # Custom User model, registration, login, logout
│   ├── courses/            # Categories, Courses, Modules, Lessons
│   ├── quizzes/            # Quizzes, Questions, AnswerOptions, Scoring
│   ├── labs/               # 6 Safe Interactive Cybersecurity Labs
│   ├── progress/           # Enrollments, Lesson Progress, Achievements, Feedback
│   ├── api/                # Django REST Framework endpoints (AJAX operations)
│   └── manage.py
├── frontend/
│   ├── static/             # Cyber theme CSS, JS animations & lab simulations
│   └── templates/          # Django Templates (layouts, accounts, courses, labs, etc.)
├── venv/                   # Python 3 virtual environment
├── requirements.txt        # Python dependencies
├── .env.example            # Environment variables template
├── .env                    # Local environment secrets & DB credentials
└── README.md
```

---

## Local Setup & Installation

### Prerequisites
* **Python 3.10+** (Tested on Python 3.13)
* **XAMPP / MySQL**: MariaDB running on port `3306`

### 1. Database Setup
Start MySQL in XAMPP and create the database:
```sql
CREATE DATABASE cyberlab_django CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
```

### 2. Configure Environment Variables
Copy `.env.example` to `.env` in the project root:
```ini
SECRET_KEY=your-secret-key-here
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=cyberlab_django
DB_USER=root
DB_PASSWORD=
DB_HOST=127.0.0.1
DB_PORT=3306
```

### 3. Virtual Environment & Dependencies
```bash
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

### 4. Database Migrations & Seeding
```bash
cd backend
python manage.py migrate
python manage.py seed_data
```

### 5. Run the Automated Test Suite
```bash
python manage.py test accounts
```

### 6. Run the Development Server
```bash
python manage.py runserver 127.0.0.1:8000
```
Visit the platform at: **[http://127.0.0.1:8000/](http://127.0.0.1:8000/)**

---

## Pre-Seeded Demo Accounts

| Role | Username | Password | Access Area |
| :--- | :--- | :--- | :--- |
| **Administrator** | `admin` | `password123` | Full Admin Portal & Django Admin (`/admin-portal/`, `/django-admin/`) |
| **Student** | `abebe` | `password123` | Student Dashboard, Courses, Quizzes, Labs (`/dashboard/`) |
| **Student** | `tigist` | `password123` | Student Dashboard |
| **Student** | `dawit` | `password123` | Student Dashboard |

---

## Interactive Cybersecurity Labs (Safe In-Browser Simulations)

All labs operate in memory with safe mock datasets and strict output encoding:
1. **SQL Injection Awareness Lab** (`/labs/sql-injection-lab/`)
2. **Cross-Site Scripting (XSS) Lab** (`/labs/xss-lab/`)
3. **Authentication Security Lab** (`/labs/auth-security-lab/`)
4. **Insecure Direct Object Reference (IDOR) Lab** (`/labs/idor-lab/`)
5. **HTTP Security Headers Lab** (`/labs/http-headers-lab/`)
6. **Password Security Lab** (`/labs/password-lab/`)
