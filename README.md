# FitZone — Django Fitness Landing Page

A Persian, RTL fitness-club landing page added to the existing Django project.

## Homepage

The homepage is served by Django at `/` using:

- `templates/home/index.html` — complete landing page markup, styles and vanilla JavaScript
- `sport/urls.py` — homepage route; existing API and admin routes remain available
- `sport/settings.py` — project-level template directory

## Features

- Persian copy, RTL layout and Vazirmatn typography
- Responsive navigation and mobile menu
- Hero section with animated statistics
- About, facilities, training programs, trainers, membership plans, testimonials, gallery and contact sections
- Scroll reveal effects and reduced-motion support
- Responsive layouts for desktop, tablet and mobile

## Run locally

Use Python 3.10+ and install the dependencies from `requirements.txt`.

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate

python -m pip install -r requirements.txt
# Copy .env.example to .env, then set your own DJANGO_SECRET_KEY.
python manage.py migrate
python manage.py runserver
```

Open `http://127.0.0.1:8000/`. The project reads environment variables from `.env` when that file exists. SQLite is the local default. For a MySQL deployment, set `DB_ENGINE=django.db.backends.mysql` and provide `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST` and `DB_PORT` as environment variables in the hosting dashboard. Also set `DJANGO_DEBUG=False`, a new `DJANGO_SECRET_KEY`, and the correct comma-separated `DJANGO_ALLOWED_HOSTS` value for the deployed domain.

**Security:** the older repository revision contained credentials in source code. Those values have been removed from the current settings file, but they remain in Git history. Rotate the database password and Django secret immediately, update deployment environment variables, and consider rewriting repository history to purge the old values. Do not reuse the exposed credentials.

## Customize before publishing

The current content is demo content for a sample club named **فیت‌زون / FITZONE**. Before using it for a real gym, update the sample address, phone number, opening hours, trainer names, membership prices and social links in `templates/home/index.html`.

The contact form is intentionally a front-end demo and does not persist or send submissions yet. Connect it to a Django view/API or a messaging service before accepting real enquiries.

Images are loaded from Unsplash and the font/icon libraries are loaded from public CDNs, so those assets require an internet connection.

## Existing backend

The existing endpoints remain under `/api/secure/` and Django Admin remains under `/admin/`.
