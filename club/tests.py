from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

from .models import ContactMessage, MemberProfile, MembershipPlan, MembershipRequest

User = get_user_model()


class ClubApiTests(APITestCase):
    def setUp(self):
        self.plan = MembershipPlan.objects.create(
            name="پلن پایه",
            slug="test-basic",
            description="عضویت آزمایشی",
            duration_days=30,
            price="1200000",
            features=["استفاده از تجهیزات"],
        )

    def test_public_overview_returns_active_plans(self):
        response = self.client.get("/api/club/public/overview/")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        plan_slugs = [item["slug"] for item in response.data["plans"]]
        self.assertIn("test-basic", plan_slugs)
        self.assertIn("basic", plan_slugs)

    def test_registration_creates_user_and_profile_with_hashed_password(self):
        response = self.client.post("/api/club/auth/register/", {
            "username": "member_one",
            "email": "member@example.com",
            "password": "StrongPass!2026",
            "phone": "09123456789",
            "first_name": "Ali",
            "last_name": "Example",
        }, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        user = User.objects.get(username="member_one")
        self.assertTrue(user.check_password("StrongPass!2026"))
        self.assertEqual(MemberProfile.objects.get(user=user).phone, "09123456789")
        self.assertIn("access", response.data)

    def test_membership_request_requires_authentication(self):
        response = self.client.post("/api/club/membership-requests/", {
            "plan": self.plan.pk,
            "full_name": "کاربر آزمایشی",
            "phone": "09123456789",
        }, format="json")
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

    def test_authenticated_member_can_submit_membership_request(self):
        user = User.objects.create_user(username="member_two", password="StrongPass!2026", email="two@example.com")
        MemberProfile.objects.create(user=user, phone="09123456789")
        self.client.force_authenticate(user=user)
        response = self.client.post("/api/club/membership-requests/", {
            "plan": self.plan.pk,
            "full_name": "عضو آزمایشی",
            "phone": "09123456789",
            "message": "برای عضویت تماس بگیرید.",
        }, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(MembershipRequest.objects.count(), 1)
        self.assertEqual(MembershipRequest.objects.first().user, user)

    def test_public_contact_form_saves_message(self):
        response = self.client.post("/api/club/contact/", {
            "full_name": "بازدیدکننده",
            "phone": "09123456789",
            "subject": "مشاوره",
            "message": "لطفاً تماس بگیرید.",
        }, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(ContactMessage.objects.count(), 1)
