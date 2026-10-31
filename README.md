# 🛡️ CyberLab Ethiopia

**Ethiopia's Interactive Cybersecurity Education Platform**

A full-stack web application built to help Ethiopian university students and beginner cybersecurity learners master security concepts through structured courses, interactive labs, quizzes, and progress tracking.

---

## Features

| Area | Features |
|------|---------|
| **Courses** | 15 courses across 5 categories · Beginner / Intermediate / Advanced · Modules + Lessons · Progress tracking |
| **Labs** | 6 interactive security labs · Safe browser-based simulations · Fictional data only |
| **Quizzes** | Multiple-choice · Server-side scoring · Attempt history · Pass/fail with explanations |
| **Dashboard** | Enrolled courses · Lesson progress · Lab completions · Achievement badges · Stats |
| **Auth** | Registration · Login · Bcrypt passwords · CSRF protection · Rate limiting · Session hardening |
| **Admin** | User management · Course management · Quiz management · Feedback review |

---

## Technology Stack

- **Frontend:** HTML5, CSS3, Bootstrap 5, Vanilla JavaScript
- **Backend:** PHP 8.2 (no frameworks — modular plain PHP)
- **Database:** MySQL / MariaDB via PDO
- **Dev Environment:** XAMPP on Windows
- **Security:** PDO prepared statements · bcrypt · CSRF tokens · session hardening

---

## Prerequisites

- **XAMPP** with Apache + MySQL running (v8.2.12+ recommended)
- **PHP 8.1+** with extensions: `pdo_mysql`, `mbstring`, `json`, `session`
- A modern web browser

---

## Installation (Windows + XAMPP)

### Step 1 — Place the project

The project must be inside XAMPP's web root:

```
C:\xampp\htdocs\CyberLab-Ethiopia\
```

If cloning from Git:
```bash
cd C:\xampp\htdocs
git clone <repository-url> CyberLab-Ethiopia
```

### Step 2 — Start XAMPP services

Open **XAMPP Control Panel** and start:
- ✅ **Apache**
- ✅ **MySQL**

### Step 3 — Create the database

**Option A — Via the included PHP seeder (recommended):**

```bash
# Import the schema first
C:\xampp\mysql\bin\mysql.exe -u root < C:\xampp\htdocs\CyberLab-Ethiopia\database\schema.sql

# Then run the PHP seeder
C:\xampp\php\php.exe C:\xampp\htdocs\CyberLab-Ethiopia\database\seed_runner.php
```

**Option B — Via phpMyAdmin:**

1. Open `http://localhost/phpmyadmin`
2. Create a database named `cyberlab_ethiopia` (utf8mb4 collation)
3. Import `database/schema.sql`
4. Import `database/seed.sql`
5. OR run the PHP seeder from CLI (Option A, step 2)

### Step 4 — Configure database (if needed)

The application uses XAMPP defaults (root user, no password). If your MySQL has a password:

Create `C:\xampp\htdocs\CyberLab-Ethiopia\config.local.php`:

```php
<?php
define('DB_HOST', 'localhost');
define('DB_NAME', 'cyberlab_ethiopia');
define('DB_USER', 'root');
define('DB_PASS', 'your_mysql_password');
```

> ⚠️ `config.local.php` is git-ignored — never commit credentials.

### Step 5 — Open the application

```
http://localhost/CyberLab-Ethiopia/public/
```

---

## Demo Accounts

> **Development only.** Change or remove these before any production deployment.

| Role | Email | Password |
|------|-------|----------|
| Admin | `admin@cyberlab.local` | `password123` |
| Student | `abebe@student.local` | `password123` |
| Student | `tigist@student.local` | `password123` |
| Student | `dawit@student.local` | `password123` |

---

## Project Structure

```
CyberLab-Ethiopia/
├── app/
│   ├── bootstrap.php           # Session init, autoloader
│   ├── config/
│   │   ├── config.php          # App constants & settings
│   │   └── database.php        # PDO singleton connection
│   ├── middleware/
│   │   ├── Auth.php            # Authentication & role checks
│   │   └── CSRF.php            # CSRF token generation & validation
│   ├── helpers/
│   │   ├── Sanitizer.php       # Output encoding helpers
│   │   └── Validator.php       # Server-side input validation
│   └── models/
│       ├── User.php            # User CRUD + rate limiting + achievements
│       ├── Course.php          # Courses + enrollment + progress
│       ├── Lesson.php          # Lessons + completion tracking
│       ├── Quiz.php            # Quizzes + server-side scoring
│       ├── Lab.php             # Labs + progress
│       └── Feedback.php        # Contact form submissions
├── database/
│   ├── schema.sql              # Complete MySQL schema (16 tables)
│   ├── seed.sql                # Reference seed (use seed_runner.php)
│   └── seed_runner.php         # PHP seeder using PDO (handles HTML content)
├── public/                     # Web root — only this folder is publicly served
│   ├── index.php               # Home page
│   ├── courses.php             # Course catalog
│   ├── course-detail.php       # Individual course + enroll
│   ├── lesson.php              # Lesson reader (auth required)
│   ├── quiz.php                # Quiz engine (auth required)
│   ├── labs.php                # Labs catalog
│   ├── lab-detail.php          # Lab runner
│   ├── dashboard.php           # Student dashboard (auth required)
│   ├── login.php               # Authentication
│   ├── register.php            # Student registration
│   ├── logout.php              # Session destruction
│   ├── about.php               # About page
│   ├── contact.php             # Feedback form
│   ├── ajax/
│   │   ├── enroll.php          # Course enrollment endpoint
│   │   └── mark_lesson_complete.php
│   ├── admin/
│   │   ├── index.php           # Admin dashboard
│   │   ├── users.php           # User management
│   │   ├── courses.php         # Course management
│   │   ├── quizzes.php         # Quiz management
│   │   └── feedback.php        # Feedback review
│   └── assets/
│       ├── css/style.css       # Full dark cybersecurity theme
│       └── js/
│           ├── main.js         # UI interactions, counters, sidebar
│           └── labs.js         # Lab simulations (SQL, XSS, IDOR, Password, Headers)
├── views/
│   ├── layouts/
│   │   ├── header.php          # Shared HTML head + navbar
│   │   └── footer.php          # Footer + Bootstrap JS
│   └── labs/                   # Lab-specific interactive HTML
│       ├── sql-injection-lab.php
│       ├── xss-lab.php
│       ├── idor-lab.php
│       ├── password-lab.php
│       └── http-headers-lab.php
├── .env.example                # Configuration template
├── .gitignore
└── README.md
```

---

## Database Design

**16 tables** in normalized form:

```
users
  └── enrollments ──────── courses ── modules ── lessons
  └── lesson_progress                              │
  └── quiz_attempts ─── quizzes ── questions ── answer_options
  └── lab_progress  ─── labs
  └── user_achievements ── achievements
  └── feedback (optional user_id)
  └── login_attempts (IP-based rate limiting)
categories (→ courses)
```

Key design decisions:
- All foreign keys use `ON DELETE CASCADE` where appropriate
- `UNIQUE KEY uk_enrollment (user_id, course_id)` prevents duplicate enrollments
- `UNIQUE KEY uk_lesson_progress (user_id, lesson_id)` — upserted on re-completion
- `answer_options.is_correct` is **never sent to the client** before quiz submission — only returned in the server-side scoring response
- `quiz_attempts.answers_json` stores submitted answers as JSON for audit purposes

---

## Security Features

| Control | Implementation |
|---------|---------------|
| **SQL Injection** | PDO prepared statements on every database operation |
| **XSS** | `htmlspecialchars()` on all user-supplied output |
| **CSRF** | `hash_equals()` token validation on every state-changing POST |
| **Password Storage** | `password_hash(PASSWORD_BCRYPT, cost=12)` — never plaintext |
| **Session Fixation** | `session_regenerate_id(true)` called after successful login |
| **Brute Force** | Login rate-limiting: 5 attempts per 15 minutes per IP |
| **Privilege Escalation** | `Auth::requireAdmin()` / `Auth::requireLogin()` on every protected page |
| **Error Disclosure** | `display_errors=Off` in production mode; generic error messages to users |
| **Credential Safety** | DB credentials in git-ignored `config.local.php`, never in committed code |

### Security Limitations (Development Version)

- `SESSION_SECURE = false` — requires HTTPS in production
- No email verification flow implemented
- No HTTPS enforcement (HSTS) — add in production
- Rate limiting uses MySQL (not Redis) — adequate for dev, consider Redis at scale
- File uploads not implemented (reduces attack surface)
- This is a **development/educational version** — harden before any public deployment

---

## Interactive Labs

All labs are **100% client-side simulations** using fictional data:

| Lab | Type | What You Learn |
|-----|------|----------------|
| SQL Injection Awareness | Simulation | Injection patterns vs parameterized queries |
| XSS Awareness | Simulation | Unsafe rendering vs htmlspecialchars() |
| Authentication Security | Simulation | Password hashing, session security |
| IDOR Prevention | Simulation | Missing vs server-side authorization |
| HTTP Security Headers | Reference | CSP, X-Frame-Options, HSTS, etc. |
| Password Security | Simulation | Strength analysis, hashing concepts |

**Safety guarantee:** No real database queries are executed. No real servers are contacted. All data used in labs is completely fictional.

---

## Testing

### Manual Test Checklist

**Authentication:**
- [ ] Register with valid data → redirected to login
- [ ] Register with duplicate email → error shown
- [ ] Login with correct credentials → dashboard
- [ ] Login with wrong password → error, attempt logged
- [ ] 5 failed logins → rate-limit message
- [ ] Admin login → admin dashboard
- [ ] Student cannot access `/admin/` → 403

**CSRF:**
- [ ] Submitting forms without valid CSRF token → rejected with 403
- [ ] Logout clears session properly

**Courses & Progress:**
- [ ] Browse courses without login
- [ ] Enroll in course (requires login)
- [ ] View lesson (requires enrollment)
- [ ] Mark lesson complete → progress updates
- [ ] Take quiz → server-side scoring → result shown

**Security:**
- [ ] Attempt to access `/admin/users.php` as student → blocked
- [ ] Attempt to change another user's role via POST → blocked

### Running PHP Syntax Check

```bash
# Check all PHP files for syntax errors
C:\xampp\php\php.exe -l C:\xampp\htdocs\CyberLab-Ethiopia\public\index.php
```

---

## Future Improvements

- [ ] Email verification on registration
- [ ] Password reset via email token
- [ ] Course completion certificates (PDF generation)
- [ ] Admin: lesson editor with rich text (TinyMCE or similar)
- [ ] Admin: per-student progress reports
- [ ] Additional labs: SSRF, File Upload, CSRF
- [ ] Video lesson support (embedded or hosted)
- [ ] Mobile-optimized lesson reader
- [ ] Multi-language support (Amharic)
- [ ] Redis-based session storage and rate limiting
- [ ] HTTPS configuration guide for production
- [ ] REST API for mobile app integration

---

## Legal & Ethical Notice

> All cybersecurity techniques described on this platform are for **educational and defensive purposes only**.
>
> Interactive labs use **fictional data in sandboxed browser simulations**. No real databases, servers, or systems are tested.
>
> Security testing must only be performed on systems you **own or have explicit written authorization** to test.
>
> Unauthorized access to computer systems is **illegal** and punishable by law.

---

*CyberLab Ethiopia — Built for Ethiopian cybersecurity learners.*
