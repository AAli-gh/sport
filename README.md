# FitZone — Django Fitness Landing Page

A Persian, RTL fitness-club landing page added to the existing Django project.

## Homepage

The homepage is served by Django at `/` using:

- `index.html` — GitHub Pages homepage
- `templates/home/index.html` — Django homepage using shared static assets
- `assets/css/site.css` — shared responsive design system
- `assets/js/site.js` — shared navigation, member flows and API integration
- `sport/urls.py` — homepage route; existing API and admin routes remain available
- `sport/settings.py` — project-level template directory

## Website pages

- `index.html` — public homepage
- `about.html` — club introduction and philosophy
- `programs.html` — training program directory with category filters
- `trainers.html` — trainer directory
- `membership.html` — membership plans and joining process
- `contact.html` — contact and enquiry form
- `login.html` / `register.html` — member authentication
- `dashboard.html` — member dashboard, subscriptions and joining requests
- `admin-dashboard.html` — staff-only summary dashboard with a link to Django Admin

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

The current content is demo content for a sample club named **فیت‌زون / FITZONE**. Before using it for a real gym, update the sample address, phone number, opening hours and social links. Replace sample trainers, images and prices through Django Admin or the seed migration data.

The public contact form submits to the Django contact API. Member registration, JWT login, membership requests and the member dashboard are connected to the new club API when the backend is deployed and the API URL is configured.

Images are loaded from Unsplash and the font/icon libraries are loaded from public CDNs, so those assets require an internet connection. The shared stylesheet and JavaScript live under `assets/`; Django exposes that folder through staticfiles, while GitHub Pages serves it directly.

## Existing backend

The existing endpoints remain under `/api/secure/` and Django Admin remains under `/admin/`.

## Club membership system

The `club` Django app adds the member and management backend without removing the legacy `secure` API.

### API routes

- `GET /api/club/public/overview/` — active plans, trainers and training programs
- `POST /api/club/auth/register/` — create a member account and profile
- `POST /api/club/auth/token/` — JWT login using username and password
- `POST /api/club/auth/token/refresh/` — refresh an access token
- `GET /api/club/auth/me/` — current member profile (JWT required)
- `GET /api/club/my/` — current member memberships and requests (JWT required)
- `POST /api/club/membership-requests/` — request a plan (JWT required)
- `POST /api/club/contact/` — public contact form
- `GET /api/club/admin/summary/` — staff-only dashboard summary
- `/admin/` — Django management panel

### First-time setup

1. Copy `.env.example` to `.env` and set a new `DJANGO_SECRET_KEY`.
2. Install dependencies: `python -m pip install -r requirements.txt`.
3. Apply migrations: `python manage.py migrate`.
4. Create an administrator: `python manage.py createsuperuser`.
5. Start Django: `python manage.py runserver`.
6. Sign in at `/admin/` and create membership plans, trainers and training programs. Only active records appear on the public landing page.

The admin can approve membership requests using **تأیید درخواست و ایجاد اشتراک**. Approval creates an active membership whose period is calculated from the selected plan.

### Deployment and GitHub Pages

GitHub Pages serves the static frontend only. Django must run on a separate Python host. The landing page currently uses `https://django-sport.iran.liara.run/api/club` as its default API base. Update `API_BASE_URL` in `assets/js/config.js` when the backend uses another domain. Django loads the same configuration from `static/js/config.js`.

Set `CORS_ALLOWED_ORIGINS` to include `https://aali-gh.github.io`. Set `DJANGO_ALLOWED_HOSTS` to the backend host, and configure `DB_ENGINE`, `DB_NAME`, `DB_USER`, `DB_PASSWORD`, `DB_HOST` and `DB_PORT` for the production database.

The frontend stores access and refresh tokens in browser session storage. Payment processing, SMS OTP and automatic renewals are not included yet; staff activate requested memberships through Django Admin.

### Tests

Run `python manage.py test club`. Tests cover public data, member registration, password hashing, authenticated membership requests and public contact submissions.


## Image credits

The updated website uses illustrative fitness photography from Unsplash. The photos are examples, not pictures of the actual club premises or confirmed staff. Replace them with real club photos before presenting the website as a tour of the physical location.

- [Palak Pitroda — modern gym interior](https://unsplash.com/photos/modern-gym-with-treadmills-and-exercise-equipment-M60S0E3XuM8)
- [Vitaly Gariev — trainer coaching a lifter](https://unsplash.com/photos/man-teaching-woman-weightlifting-in-gym-KcEoH5nbdOU)
- [Samuel Girven — dumbbell training](https://unsplash.com/photos/a-man-working-out-with-dumbs-in-a-gym-uYi2jyRpXDI)
- [Sergio Kian — gym exercise and recovery](https://unsplash.com/photos/a-group-of-people-doing-exercises-in-a-gym-F2vHthxp2dE)
- [Land O'Lakes, Inc. — strength training](https://unsplash.com/photos/woman-lifting-weights-in-a-gym-IYLLF511aOY)
- [Rodrigo Rodrigues — weight training](https://unsplash.com/photos/woman-lifting-heavy-weights-in-a-gym-SMWRje9f4uk)


The gym and training photographs were refreshed using direct Pexels CDN image URLs. They are illustrative stock images, not photos of the actual club.
