from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from secure.models import profile, Ticket, Exercise, WorkoutProgram, Article, Reservation


class GymAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user_profile = profile.objects.create(
            username='testuser',
            email='testuser@example.com',
            password='Password123!'
        )
        self.ticket = Ticket.objects.create(
            day_name='شنبه',
            gender='M',
            Pool_price=100000,
            Massage_price=50000,
            quantity=10,
            start_time='08',
            end_time='10'
        )

    def test_exercise_crud(self):
        # Create
        data = {
            'title': 'اسکوات',
            'target_muscle': 'پا',
            'description': 'حرکت تقویت عضلات پا',
            'correct_form_guide': 'زانوها از پنجه پا جلوتر نرود'
        }
        response = self.client.post('/api/secure/exercises/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        exercise_id = response.data['id']

        # Read list
        response = self.client.get('/api/secure/exercises/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

        # Read detail
        response = self.client.get(f'/api/secure/exercises/{exercise_id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'اسکوات')

    def test_workout_program_crud(self):
        exercise = Exercise.objects.create(
            title='پرس سینه',
            target_muscle='سینه',
            description='حرکت سینه با هالتر',
            correct_form_guide='کمر را آرچ کنید'
        )
        data = {
            'title': 'برنامه حجمی سینه',
            'goal': 'افزایش حجم عضلانی',
            'description': 'برنامه 4 هفته ای تمرین سینه',
            'difficulty_level': 'Intermediate',
            'exercises': [exercise.id]
        }
        response = self.client.post('/api/secure/workout_programs/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        program_id = response.data['id']

        response = self.client.get(f'/api/secure/workout_programs/{program_id}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data['exercises_detail']), 1)

    def test_article_crud(self):
        data = {
            'title': 'تغذیه مناسب قبل از تمرین',
            'content': 'مصرف کربوهیدرات‌های پیچیده قبل از ورزش...',
            'author': 'مربی علی',
            'category': 'تغذیه'
        }
        response = self.client.post('/api/secure/articles/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        response = self.client.get('/api/secure/articles/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)

    def test_reservation_crud(self):
        data = {
            'user_profile': self.user_profile.id,
            'ticket': self.ticket.id,
            'include_massage': True,
            'status': 'Confirmed'
        }
        response = self.client.post('/api/secure/reservations/', data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

        response = self.client.get('/api/secure/reservations/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
