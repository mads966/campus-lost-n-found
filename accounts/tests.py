"""Integration tests for registration, authentication and group membership."""
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from django.contrib.auth.models import Group, User
from django.test import TestCase
from django.urls import reverse
from accounts.views import is_admin
from config.permissions import create_groups


class AccountTests(TestCase):
    def setUp(self):
        create_groups()
        temp = TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        patcher = patch('reports.views.REPORT_DB', Path(temp.name) / 'reports.db')
        patcher.start()
        self.addCleanup(patcher.stop)
        self.signup = reverse('signup')
        self.login = reverse('login')
        self.browse = reverse('reports:report_list')
        self.credentials = {'username': 'student', 'email': 'student@example.com',
                            'password': 'TestPassword123!', 'verifyPassword': 'TestPassword123!'}

    def test_signup_page_loads(self):
        self.assertEqual(self.client.get(self.signup).status_code, 200)

    def test_signup_assigns_regular_group_and_logs_in(self):
        response = self.client.post(self.signup, self.credentials)
        self.assertRedirects(response, self.browse, fetch_redirect_response=False)
        user = User.objects.get(username='student')
        self.assertTrue(user.check_password(self.credentials['password']))
        self.assertTrue(user.groups.filter(name='RegularUser').exists())
        self.assertEqual(int(self.client.session['_auth_user_id']), user.pk)

    def test_signup_without_existing_group(self):
        Group.objects.filter(name='RegularUser').delete()
        response = self.client.post(self.signup, self.credentials)
        self.assertRedirects(response, self.browse, fetch_redirect_response=False)
        user = User.objects.get(username='student')
        self.assertTrue(user.groups.filter(name='RegularUser').exists())

    def test_signup_rejects_invalid_data(self):
        for changed in ({'verifyPassword': 'wrong'}, {'email': 'invalid'}, {'username': ''}):
            with self.subTest(changed=changed):
                response = self.client.post(self.signup, {**self.credentials, **changed})
                self.assertEqual(response.status_code, 200)
                self.assertFalse(User.objects.exists())

    def test_signup_rejects_duplicates(self):
        User.objects.create_user('student', 'student@example.com', 'Existing123!')
        for data in ({**self.credentials, 'username': 'STUDENT', 'email': 'other@example.com'},
                     {**self.credentials, 'username': 'other', 'email': 'STUDENT@example.com'}):
            with self.subTest(data=data):
                self.assertEqual(self.client.post(self.signup, data).status_code, 200)
                self.assertEqual(User.objects.count(), 1)

    def test_login_accepts_valid_credentials(self):
        user = User.objects.create_user('student', password='TestPassword123!')
        response = self.client.post(self.login, {'username': 'student', 'password': 'TestPassword123!'})
        self.assertRedirects(response, self.browse, fetch_redirect_response=False)
        self.assertEqual(int(self.client.session['_auth_user_id']), user.pk)

    def test_login_rejects_invalid_credentials(self):
        User.objects.create_user('student', password='TestPassword123!')
        response = self.client.post(self.login, {'username': 'student', 'password': 'wrong'})
        self.assertContains(response, 'Incorrect username or password')
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_admin_group_check(self):
        user = User.objects.create_user('staff')
        self.assertFalse(is_admin(user))
        user.groups.add(Group.objects.get(name='Admin'))
        self.assertTrue(is_admin(user))
