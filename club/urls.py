from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from .views import (
    AdminSummaryView,
    ContactMessageCreateView,
    CurrentMemberView,
    MemberDashboardView,
    MembershipRequestCreateView,
    PublicOverviewView,
    RegistrationView,
)

app_name = "club"

urlpatterns = [
    path("public/overview/", PublicOverviewView.as_view(), name="public-overview"),
    path("auth/register/", RegistrationView.as_view(), name="register"),
    path("auth/token/", TokenObtainPairView.as_view(), name="token-obtain"),
    path("auth/token/refresh/", TokenRefreshView.as_view(), name="token-refresh"),
    path("auth/me/", CurrentMemberView.as_view(), name="current-member"),
    path("my/", MemberDashboardView.as_view(), name="member-dashboard"),
    path("membership-requests/", MembershipRequestCreateView.as_view(), name="membership-request-create"),
    path("contact/", ContactMessageCreateView.as_view(), name="contact-create"),
    path("admin/summary/", AdminSummaryView.as_view(), name="admin-summary"),
]
