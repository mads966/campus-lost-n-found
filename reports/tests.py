"""Integration tests for Django report routes and the separate SQLite store."""
import tempfile
from pathlib import Path
from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse
from database import add_item, initialize_database, search_items


class ReportTests(TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.db = Path(temp.name) / 'reports.db'
        # Redirect only the database path; exercise real SQL and views.
        patcher = patch('reports.views.REPORT_DB', self.db)
        patcher.start()
        self.addCleanup(patcher.stop)
        initialize_database(self.db)
        self.submit = reverse('reports:submit_report')
        self.browse = reverse('reports:report_list')

    def test_submit_form_loads(self):
        self.assertContains(self.client.get(self.submit), 'Submit an Item Report')

    def test_lost_report_workflow(self):
        response = self.client.post(self.submit, {
            'name': 'Black backpack', 'description': 'Two zippers',
            'location': 'Library', 'type': 'Lost'}, follow=True)
        self.assertRedirects(response, self.browse)
        self.assertContains(response, 'Black backpack')
        self.assertEqual(search_items('backpack', self.db)[0]['type'], 'Lost')

    def test_found_report_workflow(self):
        response = self.client.post(self.submit, {
            'name': 'Water bottle', 'description': 'Silver',
            'location': 'Gym', 'type': 'Found'}, follow=True)
        self.assertRedirects(response, self.browse)
        self.assertContains(response, 'Water bottle')
        self.assertEqual(search_items('bottle', self.db)[0]['type'], 'Found')

    def test_invalid_submission(self):
        response = self.client.post(self.submit, {
            'name': '', 'description': 'Blue', 'location': 'Library', 'type': 'Lost'})
        self.assertContains(response, 'All fields are required')
        self.assertEqual(search_items('', self.db), [])

    def test_invalid_report_type(self):
        response = self.client.post(self.submit, {
            'name': 'Keys', 'description': 'Blue', 'location': 'Library', 'type': 'Other'})
        self.assertContains(response, 'Type must be Lost or Found')
        self.assertEqual(search_items('', self.db), [])

    def test_search_and_filter(self):
        add_item('Blue backpack', 'Canvas', 'Library', 'Lost', self.db)
        add_item('Blue bottle', 'Metal', 'Gym', 'Found', self.db)
        add_item('Wallet', 'Brown', 'Gym', 'Found', self.db)
        response = self.client.get(self.browse, {'q': 'Blue', 'type': 'Found'})
        self.assertContains(response, 'Blue bottle')
        self.assertNotContains(response, 'Blue backpack')
        self.assertNotContains(response, 'Wallet')

    def test_no_search_results(self):
        response = self.client.get(self.browse, {'q': 'umbrella'})
        self.assertContains(response, 'No reports found')
