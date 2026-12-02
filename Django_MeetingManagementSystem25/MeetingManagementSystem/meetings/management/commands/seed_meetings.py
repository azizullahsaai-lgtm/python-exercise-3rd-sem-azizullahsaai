from datetime import timedelta, time
from django.core.management.base import BaseCommand
from django.utils import timezone
from meetings.models import Meeting

class Command(BaseCommand):
    help = 'Create three fictional demonstration meetings (safe to run repeatedly).'

    def handle(self, *args, **options):
        today = timezone.localdate()
        for title, organizer, offset, status in [
            ('Database Project', 'Ahmad', 1, 'Scheduled'),
            ('Python Workshop', 'Ali', -1, 'Completed'),
            ('Weekly Review', 'Hassan', 2, 'Cancelled')]:
            Meeting.objects.get_or_create(title=title, organizer=organizer, defaults={
                'date': today + timedelta(days=offset), 'time': time(10, 0),
                'location': 'Computer Lab', 'participants': 'Demo students',
                'description': 'Fictional sample meeting.', 'status': status})
        self.stdout.write(self.style.SUCCESS('Sample meetings are ready.'))
