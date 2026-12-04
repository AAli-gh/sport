from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="ContactMessage",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("full_name", models.CharField(max_length=160, verbose_name="نام")),
                ("phone", models.CharField(max_length=20, verbose_name="شماره موبایل")),
                ("email", models.EmailField(blank=True, max_length=254, verbose_name="ایمیل")),
                ("subject", models.CharField(blank=True, max_length=180, verbose_name="موضوع")),
                ("message", models.TextField(blank=True, verbose_name="پیام")),
                ("status", models.CharField(choices=[("new", "جدید"), ("read", "خوانده شد"), ("answered", "پاسخ داده شد"), ("archived", "بایگانی")], default="new", max_length=20, verbose_name="وضعیت")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="تاریخ دریافت")),
            ],
            options={"verbose_name": "پیام تماس", "verbose_name_plural": "پیام‌های تماس", "ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="MemberProfile",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("phone", models.CharField(blank=True, max_length=20, verbose_name="شماره موبایل")),
                ("birth_date", models.DateField(blank=True, null=True, verbose_name="تاریخ تولد")),
                ("gender", models.CharField(blank=True, choices=[("female", "خانم"), ("male", "آقا"), ("other", "سایر")], max_length=10, verbose_name="جنسیت")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")),
                ("updated_at", models.DateTimeField(auto_now=True, verbose_name="آخرین ویرایش")),
                ("user", models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name="club_profile", to=settings.AUTH_USER_MODEL, verbose_name="کاربر")),
            ],
            options={"verbose_name": "پروفایل عضو", "verbose_name_plural": "پروفایل اعضا", "ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="MembershipPlan",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=120, verbose_name="نام پلن")),
                ("slug", models.SlugField(max_length=140, unique=True, verbose_name="شناسه نشانی")),
                ("description", models.CharField(blank=True, max_length=240, verbose_name="توضیح کوتاه")),
                ("duration_days", models.PositiveSmallIntegerField(default=30, verbose_name="مدت (روز)")),
                ("price", models.DecimalField(decimal_places=0, max_digits=12, verbose_name="قیمت (تومان)")),
                ("features", models.JSONField(blank=True, default=list, verbose_name="امکانات پلن")),
                ("is_featured", models.BooleanField(default=False, verbose_name="پیشنهاد ویژه")),
                ("is_active", models.BooleanField(default=True, verbose_name="فعال")),
                ("sort_order", models.PositiveSmallIntegerField(default=0, verbose_name="ترتیب نمایش")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")),
                ("updated_at", models.DateTimeField(auto_now=True, verbose_name="آخرین ویرایش")),
            ],
            options={"verbose_name": "پلن عضویت", "verbose_name_plural": "پلن‌های عضویت", "ordering": ["sort_order", "price"]},
        ),
        migrations.CreateModel(
            name="MembershipRequest",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("full_name", models.CharField(max_length=160, verbose_name="نام و نام خانوادگی")),
                ("phone", models.CharField(max_length=20, verbose_name="شماره موبایل")),
                ("message", models.TextField(blank=True, verbose_name="توضیحات")),
                ("status", models.CharField(choices=[("new", "جدید"), ("contacted", "تماس گرفته شد"), ("approved", "تأیید شد"), ("rejected", "رد شد")], default="new", max_length=20, verbose_name="وضعیت")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="تاریخ درخواست")),
                ("updated_at", models.DateTimeField(auto_now=True, verbose_name="آخرین ویرایش")),
                ("plan", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="membership_requests", to="club.membershipplan", verbose_name="پلن درخواستی")),
                ("user", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="club_membership_requests", to=settings.AUTH_USER_MODEL, verbose_name="حساب کاربری")),
            ],
            options={"verbose_name": "درخواست عضویت", "verbose_name_plural": "درخواست‌های عضویت", "ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="Membership",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("starts_on", models.DateField(blank=True, null=True, verbose_name="شروع عضویت")),
                ("ends_on", models.DateField(blank=True, null=True, verbose_name="پایان عضویت")),
                ("status", models.CharField(choices=[("pending", "در انتظار تأیید"), ("active", "فعال"), ("expired", "منقضی"), ("cancelled", "لغو شده")], default="pending", max_length=20, verbose_name="وضعیت")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ثبت")),
                ("plan", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="memberships", to="club.membershipplan", verbose_name="پلن")),
                ("request", models.OneToOneField(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="membership", to="club.membershiprequest", verbose_name="درخواست مبنا")),
                ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="club_memberships", to=settings.AUTH_USER_MODEL, verbose_name="عضو")),
            ],
            options={"verbose_name": "عضویت", "verbose_name_plural": "عضویت‌ها", "ordering": ["-created_at"]},
        ),
        migrations.CreateModel(
            name="Trainer",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=160, verbose_name="نام مربی")),
                ("title", models.CharField(blank=True, max_length=160, verbose_name="عنوان تخصص")),
                ("bio", models.TextField(blank=True, verbose_name="معرفی")),
                ("specialties", models.CharField(blank=True, max_length=300, verbose_name="تخصص‌ها")),
                ("years_experience", models.PositiveSmallIntegerField(default=0, verbose_name="سابقه (سال)")),
                ("image_url", models.URLField(blank=True, max_length=200, verbose_name="آدرس تصویر")),
                ("instagram_url", models.URLField(blank=True, max_length=200, verbose_name="اینستاگرام")),
                ("is_active", models.BooleanField(default=True, verbose_name="فعال")),
                ("sort_order", models.PositiveSmallIntegerField(default=0, verbose_name="ترتیب نمایش")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")),
            ],
            options={"verbose_name": "مربی", "verbose_name_plural": "مربیان", "ordering": ["sort_order", "name"]},
        ),
        migrations.CreateModel(
            name="TrainingProgram",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("name", models.CharField(max_length=160, verbose_name="عنوان برنامه")),
                ("slug", models.SlugField(max_length=180, unique=True, verbose_name="شناسه نشانی")),
                ("category", models.CharField(blank=True, max_length=100, verbose_name="دسته‌بندی")),
                ("description", models.TextField(verbose_name="توضیحات")),
                ("level", models.CharField(choices=[("beginner", "مبتدی"), ("intermediate", "متوسط"), ("advanced", "پیشرفته"), ("all", "همه سطوح")], default="all", max_length=20, verbose_name="سطح")),
                ("duration_minutes", models.PositiveSmallIntegerField(default=60, verbose_name="مدت جلسه (دقیقه)")),
                ("image_url", models.URLField(blank=True, max_length=200, verbose_name="آدرس تصویر")),
                ("is_active", models.BooleanField(default=True, verbose_name="فعال")),
                ("sort_order", models.PositiveSmallIntegerField(default=0, verbose_name="ترتیب نمایش")),
                ("created_at", models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")),
            ],
            options={"verbose_name": "برنامه تمرینی", "verbose_name_plural": "برنامه‌های تمرینی", "ordering": ["sort_order", "name"]},
        ),
    ]
