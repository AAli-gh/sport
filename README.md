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
python manage.py runserver
```

Open `http://127.0.0.1:8000/`.

The existing project settings currently reference an external MySQL database. Configure database access and Django environment-specific settings for your own environment before running database-dependent features or deploying.

## Customize before publishing

The current content is demo content for a sample club named **فیت‌زون / FITZONE**. Before using it for a real gym, update the sample address, phone number, opening hours, trainer names, membership prices and social links in `templates/home/index.html`.

The contact form is intentionally a front-end demo and does not persist or send submissions yet. Connect it to a Django view/API or a messaging service before accepting real enquiries.

Images are loaded from Unsplash and the font/icon libraries are loaded from public CDNs, so those assets require an internet connection.

## Existing backend

The existing endpoints remain under `/api/secure/` and Django Admin remains under `/admin/`.
