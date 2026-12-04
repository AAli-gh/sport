import re

from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError as DjangoValidationError
from django.db import transaction
from rest_framework import serializers

from .models import ContactMessage, MemberProfile, Membership, MembershipPlan, MembershipRequest, Trainer, TrainingProgram

User = get_user_model()


class RegistrationSerializer(serializers.Serializer):
    username = serializers.CharField(min_length=3, max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True, min_length=8, trim_whitespace=False)
    phone = serializers.CharField(max_length=20)
    first_name = serializers.CharField(max_length=150, required=False, allow_blank=True)
    last_name = serializers.CharField(max_length=150, required=False, allow_blank=True)

    def validate_username(self, value):
        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError("این نام کاربری قبلاً استفاده شده است.")
        return value

    def validate_email(self, value):
        value = value.strip().lower()
        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError("با این ایمیل قبلاً حساب ساخته شده است.")
        return value

    def validate_phone(self, value):
        value = re.sub(r"[\s-]", "", value)
        if not re.fullmatch(r"\+?[0-9۰-۹]{8,16}", value):
            raise serializers.ValidationError("شماره موبایل معتبر وارد کنید.")
        return value

    def validate_password(self, value):
        try:
            validate_password(value)
        except DjangoValidationError as exc:
            raise serializers.ValidationError(list(exc.messages))
        return value

    @transaction.atomic
    def create(self, validated_data):
        phone = validated_data.pop("phone")
        user = User.objects.create_user(**validated_data)
        MemberProfile.objects.create(user=user, phone=phone)
        return user


class MemberProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = MemberProfile
        fields = ["phone", "birth_date", "gender", "created_at"]


class TrainerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Trainer
        fields = ["id", "name", "title", "bio", "specialties", "years_experience", "image_url", "instagram_url"]


class TrainingProgramSerializer(serializers.ModelSerializer):
    level_display = serializers.CharField(source="get_level_display", read_only=True)

    class Meta:
        model = TrainingProgram
        fields = ["id", "name", "slug", "category", "description", "level", "level_display", "duration_minutes", "image_url"]


class MembershipPlanSerializer(serializers.ModelSerializer):
    class Meta:
        model = MembershipPlan
        fields = ["id", "name", "slug", "description", "duration_days", "price", "features", "is_featured"]


class MembershipSerializer(serializers.ModelSerializer):
    plan = MembershipPlanSerializer(read_only=True)
    status_display = serializers.CharField(source="get_status_display", read_only=True)

    class Meta:
        model = Membership
        fields = ["id", "plan", "starts_on", "ends_on", "status", "status_display", "created_at"]


class MembershipRequestReadSerializer(serializers.ModelSerializer):
    plan_name = serializers.CharField(source="plan.name", read_only=True, default="بدون پلن")
    status_display = serializers.CharField(source="get_status_display", read_only=True)

    class Meta:
        model = MembershipRequest
        fields = ["id", "full_name", "phone", "plan", "plan_name", "message", "status", "status_display", "created_at"]


class MembershipRequestCreateSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(max_length=160, required=False, allow_blank=True)
    phone = serializers.CharField(max_length=20, required=False, allow_blank=True)
    plan = serializers.PrimaryKeyRelatedField(queryset=MembershipPlan.objects.filter(is_active=True))

    class Meta:
        model = MembershipRequest
        fields = ["full_name", "phone", "plan", "message"]

    def validate_phone(self, value):
        value = re.sub(r"[\s-]", "", value)
        if value and not re.fullmatch(r"\+?[0-9۰-۹]{8,16}", value):
            raise serializers.ValidationError("شماره موبایل معتبر وارد کنید.")
        return value


class ContactMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ["full_name", "phone", "email", "subject", "message"]

    def validate_phone(self, value):
        value = re.sub(r"[\s-]", "", value)
        if not re.fullmatch(r"\+?[0-9۰-۹]{8,16}", value):
            raise serializers.ValidationError("شماره موبایل معتبر وارد کنید.")
        return value
