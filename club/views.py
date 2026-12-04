from django.contrib.auth import get_user_model
from django.utils import timezone
from rest_framework import generics, status
from rest_framework.permissions import AllowAny, IsAdminUser, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.throttling import AnonRateThrottle
from rest_framework_simplejwt.tokens import RefreshToken

from .models import ContactMessage, MemberProfile, Membership, MembershipPlan, MembershipRequest, Trainer, TrainingProgram
from .serializers import (
    ContactMessageSerializer,
    MemberProfileSerializer,
    MembershipPlanSerializer,
    MembershipRequestCreateSerializer,
    MembershipRequestReadSerializer,
    MembershipSerializer,
    RegistrationSerializer,
    TrainerSerializer,
    TrainingProgramSerializer,
)

User = get_user_model()


class PublicOverviewView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        return Response({
            "plans": MembershipPlanSerializer(MembershipPlan.objects.filter(is_active=True), many=True).data,
            "trainers": TrainerSerializer(Trainer.objects.filter(is_active=True), many=True).data,
            "programs": TrainingProgramSerializer(TrainingProgram.objects.filter(is_active=True), many=True).data,
        })


class RegistrationView(APIView):
    permission_classes = [AllowAny]
    throttle_classes = [AnonRateThrottle]

    def post(self, request):
        serializer = RegistrationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        user = serializer.save()
        refresh = RefreshToken.for_user(user)
        return Response({
            "user": {
                "id": user.pk,
                "username": user.username,
                "email": user.email,
                "first_name": user.first_name,
                "last_name": user.last_name,
            },
            "access": str(refresh.access_token),
            "refresh": str(refresh),
        }, status=status.HTTP_201_CREATED)


class CurrentMemberView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        profile, _ = MemberProfile.objects.get_or_create(user=request.user)
        return Response({
            "user": {
                "id": request.user.pk,
                "username": request.user.username,
                "email": request.user.email,
                "first_name": request.user.first_name,
                "last_name": request.user.last_name,
            },
            "profile": MemberProfileSerializer(profile).data,
        })


class MemberDashboardView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        memberships = Membership.objects.filter(user=request.user).select_related("plan")
        requests = MembershipRequest.objects.filter(user=request.user).select_related("plan")
        return Response({
            "memberships": MembershipSerializer(memberships, many=True).data,
            "requests": MembershipRequestReadSerializer(requests, many=True).data,
        })


class MembershipRequestCreateView(generics.CreateAPIView):
    serializer_class = MembershipRequestCreateSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        profile, _ = MemberProfile.objects.get_or_create(user=self.request.user)
        full_name = serializer.validated_data.get("full_name") or self.request.user.get_full_name() or self.request.user.username
        phone = serializer.validated_data.get("phone") or profile.phone
        if not phone:
            from rest_framework.exceptions import ValidationError
            raise ValidationError({"phone": "برای ثبت درخواست، شماره موبایل را وارد کنید."})
        serializer.save(user=self.request.user, full_name=full_name, phone=phone)


class ContactMessageCreateView(generics.CreateAPIView):
    serializer_class = ContactMessageSerializer
    permission_classes = [AllowAny]
    throttle_classes = [AnonRateThrottle]
    queryset = ContactMessage.objects.all()


class AdminSummaryView(APIView):
    permission_classes = [IsAdminUser]

    def get(self, request):
        today = timezone.localdate()
        return Response({
            "members": User.objects.filter(is_active=True, is_staff=False, is_superuser=False).count(),
            "active_memberships": Membership.objects.filter(status="active", ends_on__gte=today).count(),
            "pending_membership_requests": MembershipRequest.objects.filter(status="new").count(),
            "unread_messages": ContactMessage.objects.filter(status="new").count(),
            "plans": MembershipPlan.objects.filter(is_active=True).count(),
        })
