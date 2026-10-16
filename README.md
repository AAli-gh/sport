# سامانه مدیریت و رزرو بلیط مجموعه ورزشی (Sport Ticketing API)

این پروژه یک وب‌سرویس RESTful مبتنی بر **Django** و **Django REST Framework (DRF)** جهت مدیریت کاربران، احراز هویت با JWT، و فروش و مدیریت بلیط‌های مجموعه ورزشی (استخر و ماساژ) می‌باشد.

---

## 📸 تصاویر بخش‌های مختلف سامانه

### ۱. ریشه وب‌سرویس (API Root)
نمای کلی از اندپوئینت‌های موجود در وب‌سرویس:
![API Root](docs/images/api_root.png)

---

### ۲. دریافت و مشاهده لیست بلیط‌ها (Ticket Shop)
اندپوئینت جهت دریافت لیست بلیط‌های موجود بر اساس روزهای هفته و سانس‌ها:
![Ticket Shop](docs/images/ticketshop.png)

---

### ۳. ورود کاربران (Login API)
اندپوئینت ورود به حساب کاربری و دریافت توکن JWT:
![Login API](docs/images/login_api.png)

---

### ۴. ثبت‌نام کاربران (Sign Up API)
اندپوئینت ایجاد حساب کاربری جدید:
![Sign Up API](docs/images/signup_api.png)

---

### ۵. صفحه ورود پنل مدیریت (Django Admin Login)
صفحه ورود به پنل مدیریت ادمین:
![Admin Login](docs/images/admin_login.png)

---

### ۶. داشبورد مدیریت ادمین (Django Admin Dashboard)
پنل مدیریت جهت تعریف و ویرایش بلیط‌ها و مدیریت کاربران:
![Admin Dashboard](docs/images/admin_dashboard.png)

---

## ✨ ویژگی‌های کلیدی سامانه

- **احراز هویت و امنیت (Authentication & JWT):**
  - ثبت‌نام و ورود کاربر با صدور توکن JWT (`JWTAuthentication`).
  - محدودکننده تعداد درخواست (Rate Limiting) در ورود جهت جلوگیری از حملات Brute-force.
  - اعتبارسنجی فرمت ایمیل، نام کاربری و رمز عبور.

- **مدیریت فروش بلیط (Ticket Management):**
  - سانس‌بندی مجزا برای آقایان (M) و بانوان (F) بر اساس روزهای هفته.
  - قیمت‌گذاری مجزا برای استخر و ماساژ.
  - تعیین ظرفیت (تعداد) و زمان شروع/پایان سانس.

- **پشتیبانی از دیتابیس‌های چندگانه:**
  - پشتیبانی از **MySQL / MariaDB** برای محیط پروداکشن.
  - امکان سوئیچ به **SQLite** جهت توسعه و تست سریع محلی با متغیر محیطی `USE_SQLITE=true`.

---

## 🛠️ پیش‌نیازها و راه‌اندازی پروژه

### پیش‌نیازها
- پایتون نسخه 3.10 یا بالاتر
- `pip`

### مراحل نصب و راه‌اندازی

1. **کلون کردن مخزن و ورود به پوشه پروژه:**
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. **نصب وابستگی‌ها:**
   ```bash
   pip install -r requirements.txt
   ```

3. **تنظیم متغیرهای محیطی و اجرای Migrationها:**
   جهت اجرا با دیتابیس SQLite محلی:
   ```bash
   USE_SQLITE=true python manage.py migrate
   ```

4. **ایجاد کاربر مدیر (Superuser):**
   ```bash
   USE_SQLITE=true python manage.py createsuperuser
   ```

5. **اجرای سرور توسعه:**
   ```bash
   USE_SQLITE=true python manage.py runserver
   ```
   سرور در آدرس `http://127.0.0.1:8000/` در دسترس خواهد بود.

---

## 📡 آدرس اندپوئینت‌های API

| روش (Method) | آدرس اندپوئینت (Endpoint) | توضیحات |
| :--- | :--- | :--- |
| `POST` | `/api/secure/sign_up/` | ثبت‌نام کاربر جدید و دریافت توکن اولیه |
| `POST` | `/api/secure/Login/` | ورود کاربر و صدور توکن JWT |
| `GET` | `/api/secure/Getuser/` | دریافت اطلاعات پروفایل کاربر جاری (نیازمند توکن JWT) |
| `GET` | `/api/secure/ticketshop_get/` | دریافت لیست کلیه بلیط‌های تعریف شده |
| `POST` | `/api/secure/TicketShop/` | ایجاد یا به‌روزرسانی بلیط (مخصوص مدیران) |
| `GET` | `/admin/` | پنل مدیریت کامل جنگو |

---

## 🧪 اجرای تست‌ها

برای اجرای تست‌های واحد پروژه دستور زیر را وارد کنید:
```bash
USE_SQLITE=true python manage.py test
```
