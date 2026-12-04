from django.conf import settings
from django.db import models


class MemberProfile(models.Model):
    GENDER_CHOICES = [
        ("female", "خانم"),
        ("male", "آقا"),
        ("other", "سایر"),
    ]
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="club_profile", verbose_name="کاربر")
    phone = models.CharField(max_length=20, blank=True, verbose_name="شماره موبایل")
    birth_date = models.DateField(null=True, blank=True, verbose_name="تاریخ تولد")
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True, verbose_name="جنسیت")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="آخرین ویرایش")

    class Meta:
        verbose_name = "پروفایل عضو"
        verbose_name_plural = "پروفایل اعضا"
        ordering = ["-created_at"]

    def __str__(self):
        return self.user.get_full_name() or self.user.username


class Trainer(models.Model):
    name = models.CharField(max_length=160, verbose_name="نام مربی")
    title = models.CharField(max_length=160, blank=True, verbose_name="عنوان تخصص")
    bio = models.TextField(blank=True, verbose_name="معرفی")
    specialties = models.CharField(max_length=300, blank=True, verbose_name="تخصص‌ها")
    years_experience = models.PositiveSmallIntegerField(default=0, verbose_name="سابقه (سال)")
    image_url = models.URLField(blank=True, verbose_name="آدرس تصویر")
    instagram_url = models.URLField(blank=True, verbose_name="اینستاگرام")
    is_active = models.BooleanField(default=True, verbose_name="فعال")
    sort_order = models.PositiveSmallIntegerField(default=0, verbose_name="ترتیب نمایش")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")

    class Meta:
        verbose_name = "مربی"
        verbose_name_plural = "مربیان"
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name


class TrainingProgram(models.Model):
    LEVEL_CHOICES = [
        ("beginner", "مبتدی"),
        ("intermediate", "متوسط"),
        ("advanced", "پیشرفته"),
        ("all", "همه سطوح"),
    ]
    name = models.CharField(max_length=160, verbose_name="عنوان برنامه")
    slug = models.SlugField(max_length=180, unique=True, verbose_name="شناسه نشانی")
    category = models.CharField(max_length=100, blank=True, verbose_name="دسته‌بندی")
    description = models.TextField(verbose_name="توضیحات")
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES, default="all", verbose_name="سطح")
    duration_minutes = models.PositiveSmallIntegerField(default=60, verbose_name="مدت جلسه (دقیقه)")
    image_url = models.URLField(blank=True, verbose_name="آدرس تصویر")
    is_active = models.BooleanField(default=True, verbose_name="فعال")
    sort_order = models.PositiveSmallIntegerField(default=0, verbose_name="ترتیب نمایش")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")

    class Meta:
        verbose_name = "برنامه تمرینی"
        verbose_name_plural = "برنامه‌های تمرینی"
        ordering = ["sort_order", "name"]

    def __str__(self):
        return self.name


class MembershipPlan(models.Model):
    name = models.CharField(max_length=120, verbose_name="نام پلن")
    slug = models.SlugField(max_length=140, unique=True, verbose_name="شناسه نشانی")
    description = models.CharField(max_length=240, blank=True, verbose_name="توضیح کوتاه")
    duration_days = models.PositiveSmallIntegerField(default=30, verbose_name="مدت (روز)")
    price = models.DecimalField(max_digits=12, decimal_places=0, verbose_name="قیمت (تومان)")
    features = models.JSONField(default=list, blank=True, verbose_name="امکانات پلن")
    is_featured = models.BooleanField(default=False, verbose_name="پیشنهاد ویژه")
    is_active = models.BooleanField(default=True, verbose_name="فعال")
    sort_order = models.PositiveSmallIntegerField(default=0, verbose_name="ترتیب نمایش")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ایجاد")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="آخرین ویرایش")

    class Meta:
        verbose_name = "پلن عضویت"
        verbose_name_plural = "پلن‌های عضویت"
        ordering = ["sort_order", "price"]

    def __str__(self):
        return self.name


class MembershipRequest(models.Model):
    STATUS_CHOICES = [
        ("new", "جدید"),
        ("contacted", "تماس گرفته شد"),
        ("approved", "تأیید شد"),
        ("rejected", "رد شد"),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="club_membership_requests", verbose_name="حساب کاربری")
    full_name = models.CharField(max_length=160, verbose_name="نام و نام خانوادگی")
    phone = models.CharField(max_length=20, verbose_name="شماره موبایل")
    plan = models.ForeignKey(MembershipPlan, on_delete=models.SET_NULL, null=True, blank=True, related_name="membership_requests", verbose_name="پلن درخواستی")
    message = models.TextField(blank=True, verbose_name="توضیحات")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new", verbose_name="وضعیت")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ درخواست")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="آخرین ویرایش")

    class Meta:
        verbose_name = "درخواست عضویت"
        verbose_name_plural = "درخواست‌های عضویت"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} - {self.get_status_display()}"


class Membership(models.Model):
    STATUS_CHOICES = [
        ("pending", "در انتظار تأیید"),
        ("active", "فعال"),
        ("expired", "منقضی"),
        ("cancelled", "لغو شده"),
    ]
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="club_memberships", verbose_name="عضو")
    plan = models.ForeignKey(MembershipPlan, on_delete=models.PROTECT, related_name="memberships", verbose_name="پلن")
    request = models.OneToOneField(MembershipRequest, on_delete=models.SET_NULL, null=True, blank=True, related_name="membership", verbose_name="درخواست مبنا")
    starts_on = models.DateField(null=True, blank=True, verbose_name="شروع عضویت")
    ends_on = models.DateField(null=True, blank=True, verbose_name="پایان عضویت")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="pending", verbose_name="وضعیت")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ ثبت")

    class Meta:
        verbose_name = "عضویت"
        verbose_name_plural = "عضویت‌ها"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.user.username} - {self.plan.name}"


class ContactMessage(models.Model):
    STATUS_CHOICES = [
        ("new", "جدید"),
        ("read", "خوانده شد"),
        ("answered", "پاسخ داده شد"),
        ("archived", "بایگانی"),
    ]
    full_name = models.CharField(max_length=160, verbose_name="نام")
    phone = models.CharField(max_length=20, verbose_name="شماره موبایل")
    email = models.EmailField(blank=True, verbose_name="ایمیل")
    subject = models.CharField(max_length=180, blank=True, verbose_name="موضوع")
    message = models.TextField(blank=True, verbose_name="پیام")
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default="new", verbose_name="وضعیت")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاریخ دریافت")

    class Meta:
        verbose_name = "پیام تماس"
        verbose_name_plural = "پیام‌های تماس"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.full_name} - {self.phone}"
