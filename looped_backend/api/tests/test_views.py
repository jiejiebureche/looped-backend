from django.urls import reverse
from rest_framework.test import APITestCase
from django.contrib.auth import get_user_model

User = get_user_model()

class UserAPIViewTests(APITestCase):

    def test_user_registration(self):
        url = reverse('api:register_api')
        body = {
            'email': 'test@example.com',
            'password': 'testpassword123'
        }
        response = self.client.post(url, body, format='json')
        self.assertEqual(response.status_code, 201)
        user = User.objects.filter(email=body['email']).first()
        self.assertIsNotNone(user)
        self.assertTrue(user.check_password(body['password']))
        
    def test_double_emails(self):
        user = User.objects.create_user(
            email='test@example.com',
            password='testpassword123'
        )
        url = reverse('api:register_api')
        body = {
            'email': 'test@example.com',
            'password': 'testpassword123'
        }
        response = self.client.post(url, body, format='json')
        self.assertEqual(response.status_code, 400)