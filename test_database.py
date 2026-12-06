"""Unit-level validation and SQLite integration tests for report storage."""
import tempfile
import unittest
from pathlib import Path

from database import add_item, initialize_database, search_items, update_status


class DatabaseTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.db = Path(temp.name) / 'reports.db'
        initialize_database(self.db)

    def test_required_fields(self):
        for data in [('', 'blue', 'Library'), ('Keys', ' ', 'Library'),
                     ('Keys', 'blue', '')]:
            with self.subTest(data=data):
                with self.assertRaisesRegex(ValueError, 'All fields are required'):
                    add_item(*data, 'Lost', self.db)
        self.assertEqual(search_items('', self.db), [])

    def test_invalid_type(self):
        with self.assertRaisesRegex(ValueError, 'Type must be Lost or Found'):
            add_item('Keys', 'blue', 'Library', 'Other', self.db)
        self.assertEqual(search_items('', self.db), [])

    def test_invalid_status(self):
        with self.assertRaisesRegex(ValueError, 'Invalid status'):
            update_status(1, 'Unknown', self.db)

    def test_save_and_retrieve_both_types(self):
        for kind in ('Lost', 'Found'):
            item_id = add_item('Keys', 'blue', 'Library', kind, self.db)
            item = next(i for i in search_items('Keys', self.db) if i['id'] == item_id)
            self.assertEqual((item['name'], item['description'], item['location'],
                              item['type'], item['status']),
                             ('Keys', 'blue', 'Library', kind, 'Open'))

    def test_search_fields_and_no_match(self):
        item_id = add_item('Keys', 'blue keyring', 'Library', 'Lost', self.db)
        add_item('Wallet', 'brown', 'Gym', 'Found', self.db)
        for term in ('keys', 'blue', 'Library'):
            with self.subTest(term=term):
                self.assertEqual([i['id'] for i in search_items(term, self.db)], [item_id])
        self.assertEqual(search_items('umbrella', self.db), [])

    def test_returned_status(self):
        item_id = add_item('Keys', 'blue', 'Library', 'Lost', self.db)
        self.assertTrue(update_status(item_id, 'Returned', self.db))
        self.assertEqual(search_items('Keys', self.db)[0]['status'], 'Returned')
        self.assertFalse(update_status(9999, 'Returned', self.db))
