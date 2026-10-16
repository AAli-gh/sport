from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status
from secure.models import Ticket

class TicketAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.ticket = Ticket.objects.create(
            day_name='شنبه',
            gender='M',
            Pool_price=100000,
            Massage_price=150000,
            quantity=10,
            start_time='08',
            end_time='20'
        )

    def test_get_ticket_list(self):
        response = self.client.get('/api/secure/ticketshop_get/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['day_name'], 'شنبه')
