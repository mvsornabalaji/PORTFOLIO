# Sorna Balaji - Personal Portfolio Website

A modern, high-impact, full-stack personal portfolio website designed for **Sorna Balaji**, bridging **Web Development (Python/Flask, PHP, JavaScript)** and **Railway Signalling Engineering (TCAS/Kavach, Electronic Interlocking)**.

Built with a dark glassmorphism theme, glowing gradient elements, smooth micro-animations, interactive project filtering, real-time railway telemetry visual simulator, AJAX contact form, PDF resume delivery, and an admin management dashboard.

---

## 1. Project Features

- **Hero Section**: Animated typing text, glassmorphism hero banner, quick action buttons ("Download Resume", "View Projects"), social links, and scroll-down indicator.
- **About Section**: Professional summary, career objectives, developer profile, and numerical impact counters.
- **Interactive Skills Section**: Categorized technical skills (Frontend, Backend, Database, Other, Railway Signalling) with scroll-animated progress bars.
- **Railway Signalling Engineering Showcase**: Dedicated cards for **TCAS / Kavach** (Train Collision Avoidance System) and **Electronic Interlocking (EI)** with an interactive real-time telemetry simulator (signal status lights, auto-brake status).
- **Projects Portfolio**: Filterable project cards (All, Python, PHP, Railway) with detail modal popups, tech badges, GitHub links, and live demo buttons.
- **Experience & Education Timelines**: Animated vertical nodes detailing M.Sc Computer Science at St. John's College and career milestones.
- **Certifications Section**: Certificate cards for Python, Web Development, PHP, and TCAS/Kavach with preview modals.
- **Resume Handling**: Flask backend serving downloadable and viewable PDF resume from `/static/resume/`.
- **AJAX Contact Form**: Full field validation (Name, Email, Message) with instant feedback banners saving messages directly to MySQL.
- **Admin Dashboard**: Secure session authentication (`/admin/login`), stats overview, contact message deletion, project CRUD operations, and skill management.
- **Dark/Light Mode Switcher**: Toggle theme with state saved in `localStorage`.
- **SEO & Performance**: Open Graph metadata, semantic HTML5, `robots.txt`, `sitemap.xml`, and SVG favicons.

---

## 2. Technologies Used

- **Frontend**: HTML5, CSS3 (Vanilla Glassmorphism CSS), JavaScript (ES6 Modules)
- **Backend**: Python 3.x, Flask 3.0
- **Database**: MySQL via SQLAlchemy and PyMySQL
- **Icons**: Font Awesome 6.4.0
- **Security**: Werkzeug password hashing, session cookies, input sanitization

---

## 3. Directory Structure

```
portfolio/
├── app.py                     # Main application entry point & data seeder
├── config.py                  # App configuration & environment loader
├── requirements.txt           # Python package dependencies
├── .env                       # Local environment variables
├── .env.example               # Environment variables template
├── .gitignore                 # Version control exclusions
├── README.md                  # Complete documentation
├── instance/
│   └── portfolio_mysql.sql    # MySQL schema and data import
│
├── models/
│   ├── __init__.py            # SQLAlchemy database object
│   ├── user.py                # Admin user authentication model
│   ├── project.py             # Projects data model
│   ├── message.py             # Contact form messages model
│   └── skill.py               # Skills & proficiency model
│
├── routes/
│   ├── __init__.py
│   ├── main.py                # Public portfolio pages & resume serving
│   ├── contact.py             # AJAX contact POST handler
│   └── admin.py               # Admin login & dashboard management
│
├── templates/
│   ├── base.html              # Base Jinja2 layout with header & footer
│   ├── index.html             # Single-page interactive portfolio
│   ├── login.html             # Admin login page
│   ├── admin_dashboard.html   # Full admin control panel
│   ├── robots.txt             # SEO robots rules
│   └── sitemap.xml            # SEO sitemap
│
└── static/
    ├── css/
    │   └── style.css          # Glassmorphism design system & responsiveness
    ├── js/
    │   └── script.js          # Animations, AJAX, project modal, filters, simulator
    ├── images/                # Project thumbnails & graphics
    ├── resume/
    │   └── sorna_balaji_resume.pdf  # Downloadable PDF resume
    └── favicon.svg            # Custom logo favicon
```

---

## 4. VS Code Setup & Installation Instructions

Before running the app:

1. Start MySQL in XAMPP and open phpMyAdmin.
2. Use phpMyAdmin's **Import** tab to import `instance/portfolio_mysql.sql`. The dump creates and selects the `portfolio_db` database and loads its tables and records.
3. Set `MYSQL_HOST`, `MYSQL_PORT`, `MYSQL_DATABASE`, `MYSQL_USER`, and `MYSQL_PASSWORD` in `.env` to match your MySQL setup. The provided `root`/blank-password values are only XAMPP defaults; use the password configured for your MySQL account.
4. Start the Flask app as described below.

The app connects to the MySQL database named `portfolio_db`; it does not open the `.sql` file directly. The dump contains `DROP TABLE IF EXISTS` statements, so importing it replaces any existing tables with the dump's data. Back up the database first if it already contains records you need to keep.

Follow these exact commands in terminal (VS Code / PowerShell / Command Prompt):

### Step 1: Open Terminal in Project Directory
```bash
cd c:\xampp\htdocs\portfolio
```

### Step 2: Create Python Virtual Environment
```bash
python -m venv venv
```

### Step 3: Activate Virtual Environment
- **Windows (PowerShell)**:
  ```powershell
  .\venv\Scripts\Activate.ps1
  ```
- **Windows (CMD)**:
  ```cmd
  venv\Scripts\activate.bat
  ```

### Step 4: Install Required Packages
```bash
pip install -r requirements.txt
```

### Step 5: Run the Flask Application
```bash
python app.py
```

Open your browser and navigate to:
[http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## 5. Admin Dashboard Access

- **Admin Login URL**: `http://127.0.0.1:5000/admin/login`
- **Default Username**: `admin`
- **Default Password**: `admin123`

*(Password is hashed using Werkzeug `generate_password_hash` on automatic database initialization).*

---

## 6. How to Customize Portfolio Information

- **Modify Personal Details**: Edit `templates/index.html` (Hero description, About text, Education, Experience).
- **Update Resume PDF**: Replace `static/resume/sorna_balaji_resume.pdf` with your updated resume file.
- **Add/Edit Projects**: Log into `/admin/dashboard` to add, edit, or delete projects directly from the web interface.
- **MySQL connection**: Set `DATABASE_URL` in `.env` to `mysql+pymysql://username:password@localhost/portfolio_db`.

---

## 7. Deployment Instructions

### Deploying to Render / Heroku / PythonAnywhere:
1. Set Environment variables (`SECRET_KEY`, `FLASK_ENV=production`).
2. Run database migration script or let `app.py` auto-seed on initial launch.
3. Use `gunicorn app:app` as the WSGI web server command.
