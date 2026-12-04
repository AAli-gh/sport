from datetime import timedelta

from django.contrib import admin, messages
from django.utils import timezone

from .models import ContactMessage, MemberProfile, Membership, MembershipPlan, MembershipRequest, Trainer, TrainingProgram


@admin.action(description="تأیید درخواست و ایجاد اشتراک")
def approve_membership_requests(modeladmin, request, queryset):
    created_count = 0
    skipped_count = 0
    today = timezone.localdate()

    for item in queryset.select_related("plan", "user"):
        if item.status == "approved" or item.plan is None or item.user is None:
            skipped_count += 1
            continue
        _, created = Membership.objects.get_or_create(
            request=item,
            defaults={
                "user": item.user,
                "plan": item.plan,
                "starts_on": today,
                "ends_on": today + timedelta(days=item.plan.duration_days - 1),
                "status": "active",
            },
        )
        item.status = "approved"
        item.save(update_fields=["status", "updated_at"])
        created_count += int(created)

    modeladmin.message_user(
        request,
        f"{created_count} اشتراک ایجاد شد؛ {skipped_count} درخواست به دلیل اطلاعات ناقص یا تأیید قبلی رد شد.",
        level=messages.SUCCESS if created_count else messages.WARNING,
    )


@admin.register(MemberProfile)
class MemberProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "phone", "gender", "birth_date", "created_at")
    search_fields = ("user__username", "user__email", "user__first_name", "user__last_name", "phone")
    list_filter = ("gender", "created_at")
    autocomplete_fields = ("user",)


@admin.register(MembershipPlan)
class MembershipPlanAdmin(admin.ModelAdmin):
    list_display = ("name", "price", "duration_days", "is_featured", "is_active", "sort_order")
    list_editable = ("price", "is_featured", "is_active", "sort_order")
    list_filter = ("is_active", "is_featured")
    search_fields = ("name", "slug")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(MembershipRequest)
class MembershipRequestAdmin(admin.ModelAdmin):
    list_display = ("full_name", "phone", "plan", "status", "created_at")
    list_filter = ("status", "created_at", "plan")
    search_fields = ("full_name", "phone", "user__username", "user__email")
    autocomplete_fields = ("user",)
    actions = (approve_membership_requests,)


@admin.register(Membership)
class MembershipAdmin(admin.ModelAdmin):
    list_display = ("user", "plan", "starts_on", "ends_on", "status", "created_at")
    list_filter = ("status", "plan", "starts_on", "ends_on")
    search_fields = ("user__username", "user__email", "user__first_name", "user__last_name")
    autocomplete_fields = ("user", "plan", "request")


@admin.register(Trainer)
class TrainerAdmin(admin.ModelAdmin):
    list_display = ("name", "title", "years_experience", "is_active", "sort_order")
    list_editable = ("is_active", "sort_order")
    list_filter = ("is_active",)
    search_fields = ("name", "title", "specialties")


@admin.register(TrainingProgram)
class TrainingProgramAdmin(admin.ModelAdmin):
    list_display = ("name", "category", "level", "duration_minutes", "is_active", "sort_order")
    list_editable = ("is_active", "sort_order")
    list_filter = ("is_active", "level", "category")
    search_fields = ("name", "description", "category")
    prepopulated_fields = {"slug": ("name",)}


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ("full_name", "phone", "subject", "status", "created_at")
    list_editable = ("status",)
    list_filter = ("status", "created_at")
    search_fields = ("full_name", "phone", "email", "message")


admin.site.site_header = "مدیریت باشگاه فیت‌زون"
admin.site.site_title = "پنل مدیریت فیت‌زون"
admin.site.index_title = "مدیریت اطلاعات باشگاه"
