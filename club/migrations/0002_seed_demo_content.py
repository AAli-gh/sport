from decimal import Decimal

from django.db import migrations


def create_demo_content(apps, schema_editor):
    MembershipPlan = apps.get_model("club", "MembershipPlan")
    Trainer = apps.get_model("club", "Trainer")
    TrainingProgram = apps.get_model("club", "TrainingProgram")

    plans = [
        {
            "name": "پایه", "slug": "basic", "description": "برای شروع یک مسیر تازه",
            "duration_days": 30, "price": Decimal("1200000"),
            "features": ["دسترسی به تجهیزات عمومی", "استفاده از فضای تمرین", "رختکن و امکانات رفاهی", "راهنمایی اولیه تمرین"],
            "is_featured": False, "sort_order": 1,
        },
        {
            "name": "حرفه‌ای", "slug": "professional", "description": "برای پیشرفت هدفمند",
            "duration_days": 90, "price": Decimal("2400000"),
            "features": ["تمام امکانات پلن پایه", "برنامه تمرینی اختصاصی", "مشاوره دوره‌ای مربی", "ارزیابی روند پیشرفت"],
            "is_featured": True, "sort_order": 2,
        },
        {
            "name": "VIP", "slug": "vip", "description": "تجربه تمرینی اختصاصی",
            "duration_days": 30, "price": Decimal("4500000"),
            "features": ["تمام امکانات پلن حرفه‌ای", "جلسات مربی خصوصی", "مشاوره تغذیه", "پیگیری اختصاصی برنامه"],
            "is_featured": False, "sort_order": 3,
        },
    ]
    for item in plans:
        MembershipPlan.objects.get_or_create(slug=item["slug"], defaults=item)

    trainers = [
        {
            "name": "مربی نمونه قدرت", "title": "تمرینات قدرتی و عضله‌سازی",
            "specialties": "بدنسازی، قدرت", "years_experience": 8,
            "image_url": "https://images.unsplash.com/photo-1567013127542-490d757e51fc?auto=format&fit=crop&w=700&q=80",
            "sort_order": 1,
        },
        {
            "name": "مربی نمونه فیتنس", "title": "تناسب اندام و آمادگی جسمانی",
            "specialties": "فیتنس، چربی‌سوزی", "years_experience": 6,
            "image_url": "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?auto=format&fit=crop&w=700&q=80",
            "sort_order": 2,
        },
        {
            "name": "مربی نمونه خصوصی", "title": "برنامه‌ریزی و تمرین خصوصی",
            "specialties": "تمرین خصوصی", "years_experience": 5,
            "image_url": "https://images.unsplash.com/photo-1571019613454-1cb2f99b2d8b?auto=format&fit=crop&w=700&q=80",
            "sort_order": 3,
        },
    ]
    for item in trainers:
        Trainer.objects.get_or_create(name=item["name"], defaults=item)

    programs = [
        {
            "name": "بدنسازی و عضله‌سازی", "slug": "strength-building", "category": "قدرت",
            "description": "ساخت قدرت، حجم و استقامت عضلانی", "level": "all",
            "duration_minutes": 60,
            "image_url": "https://images.unsplash.com/photo-1583454110551-21f2fa2afe61?auto=format&fit=crop&w=850&q=80",
            "sort_order": 1,
        },
        {
            "name": "فیتنس و چربی‌سوزی", "slug": "fitness-fat-loss", "category": "تناسب اندام",
            "description": "افزایش تحرک و رسیدن به فرم دلخواه", "level": "all",
            "duration_minutes": 50,
            "image_url": "https://images.unsplash.com/photo-1517836357463-d25dfeac3438?auto=format&fit=crop&w=850&q=80",
            "sort_order": 2,
        },
        {
            "name": "تمرینات هوازی", "slug": "cardio-training", "category": "استقامت",
            "description": "بهبود استقامت و سلامت قلب", "level": "beginner",
            "duration_minutes": 40,
            "image_url": "https://images.unsplash.com/photo-1534258936925-c58bed479fcb?auto=format&fit=crop&w=850&q=80",
            "sort_order": 3,
        },
    ]
    for item in programs:
        TrainingProgram.objects.get_or_create(slug=item["slug"], defaults=item)


def remove_demo_content(apps, schema_editor):
    apps.get_model("club", "MembershipPlan").objects.filter(slug__in=["basic", "professional", "vip"]).delete()
    apps.get_model("club", "Trainer").objects.filter(name__startswith="مربی نمونه").delete()
    apps.get_model("club", "TrainingProgram").objects.filter(slug__in=["strength-building", "fitness-fat-loss", "cardio-training"]).delete()


class Migration(migrations.Migration):
    dependencies = [
        ("club", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(create_demo_content, remove_demo_content),
    ]
