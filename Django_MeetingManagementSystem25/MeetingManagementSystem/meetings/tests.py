from django.test import TestCase
from django.urls import reverse
from .models import Meeting
from .services import save_meeting, search_meetings, statistics

class MeetingTests(TestCase):
    def setUp(self):
        self.data = {'title': 'Python Workshop', 'organizer': 'Ali', 'date': '2027-01-05', 'time': '09:00', 'location': 'Lab'}
        self.meeting, errors = save_meeting(self.data)
        self.assertIsNone(errors)

    def test_create_and_search(self):
        self.assertEqual(self.meeting.status, 'Scheduled')
        self.assertEqual(search_meetings('python').count(), 1)
        self.assertEqual(search_meetings('unknown').count(), 0)

    def test_validation(self):
        for data in ({**self.data, 'date': 'bad'}, {**self.data, 'status': 'bad'}, {**self.data, 'title': ''}):
            meeting, errors = save_meeting(data)
            self.assertIsNone(meeting)
            self.assertTrue(errors)

    def test_update_delete_and_statistics(self):
        meeting, errors = save_meeting({'status': 'Completed'}, self.meeting)
        self.assertIsNone(errors)
        self.assertEqual(statistics()['completed'], 1)
        meeting.delete()
        self.assertEqual(statistics()['total'], 0)

    def test_json_pages(self):
        self.assertEqual(self.client.get(reverse('dashboard')).json()['statistics']['total'], 1)
        self.assertEqual(len(self.client.get(reverse('meeting_list'), {'q': 'python'}).json()['meetings']), 1)
        self.assertEqual(self.client.get(reverse('meeting_detail', args=[self.meeting.pk])).json()['title'], 'Python Workshop')
        self.assertEqual(self.client.get(reverse('meeting_detail', args=[999])).status_code, 404)
        self.assertEqual(self.client.post(reverse('meeting_list')).status_code, 405)
