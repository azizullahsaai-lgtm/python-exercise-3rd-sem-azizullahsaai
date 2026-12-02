from django.core.management.base import BaseCommand
from meetings.models import Meeting
from meetings.services import search_meetings, statistics, serialize, save_meeting

class Command(BaseCommand):
    help = 'Open the interactive Python meeting manager.'

    def handle(self, *args, **options):
        actions = {'1': self.dashboard, '2': self.create, '3': self.list_all,
                   '4': self.search, '5': self.details, '6': self.update,
                   '7': self.delete, '8': self.change_status}
        while True:
            self.stdout.write('\n' + '=' * 52)
            self.stdout.write(self.style.SUCCESS('          MEETING MANAGEMENT SYSTEM'))
            self.stdout.write('=' * 52)
            self.stdout.write('1. Dashboard          2. Create meeting\n3. All meetings       4. Search / filter\n5. Meeting details    6. Update meeting\n7. Delete meeting     8. Change status\n0. Exit')
            try:
                choice = input('Choose an option: ').strip()
                if choice == '0':
                    self.stdout.write('Goodbye!')
                    return
                if choice in actions:
                    actions[choice]()
                else:
                    self.stdout.write(self.style.WARNING('Please choose a valid option.'))
            except (EOFError, KeyboardInterrupt):
                self.stdout.write('\nGoodbye!')
                return

    def dashboard(self):
        for label, count in statistics().items():
            self.stdout.write(f'{label.title():12}: {count}')
        self.stdout.write('\nRecently created meetings:')
        self.show_rows(Meeting.objects.order_by('-created_at', '-id')[:5])

    def show_rows(self, meetings):
        self.stdout.write(f'{"ID":>4}  {"Date":10}  {"Time":5}  {"Status":10}  {"Title":30}  Organizer')
        self.stdout.write('-' * 86)
        found = False
        for m in meetings:
            found = True
            self.stdout.write(f'{m.pk:>4}  {m.date}  {m.time:%H:%M}  {m.status:10}  {m.title[:30]:30}  {m.organizer}')
        if not found:
            self.stdout.write('No meetings found.')

    def list_all(self):
        self.show_rows(search_meetings())

    def search(self):
        query = input('Keyword (Enter for all): ').strip()
        status = input('Status (Scheduled/Completed/Cancelled or Enter for all): ').strip().capitalize()
        if status and status not in Meeting.Status.values:
            self.stdout.write(self.style.ERROR('Invalid status.'))
            return
        self.show_rows(search_meetings(query, status))

    def select(self):
        try:
            pk = int(input('Meeting ID: '))
        except ValueError:
            self.stdout.write(self.style.ERROR('Enter a valid integer ID.'))
            return None
        meeting = Meeting.objects.filter(pk=pk).first()
        if not meeting:
            self.stdout.write(self.style.ERROR('Meeting not found.'))
        return meeting

    def details(self):
        meeting = self.select()
        if meeting:
            for key, value in serialize(meeting).items():
                self.stdout.write(f'{key.replace("_", " ").title()}: {value}')

    def collect(self, meeting=None):
        labels = {'title': 'Title', 'organizer': 'Organizer', 'participants': 'Participants',
                  'date': 'Date (YYYY-MM-DD)', 'time': 'Time (HH:MM)', 'location': 'Location',
                  'description': 'Description', 'status': 'Status (Scheduled/Completed/Cancelled)'}
        data = {}
        for field, label in labels.items():
            current = getattr(meeting, field) if meeting else ('Scheduled' if field == 'status' else '')
            value = input(f'{label} [{current}]: ').strip()
            if value == '-' and field in ('participants', 'description'):
                data[field] = ''
            elif value:
                data[field] = value.capitalize() if field == 'status' else value
        return data

    def persist(self, data, meeting=None):
        saved, errors = save_meeting(data, meeting)
        if errors:
            for field, messages in errors.items():
                for message in messages:
                    self.stdout.write(self.style.ERROR(f'{field}: {message}'))
        else:
            self.stdout.write(self.style.SUCCESS(f'Meeting #{saved.pk} saved successfully.'))

    def create(self):
        self.persist(self.collect())

    def update(self):
        meeting = self.select()
        if meeting:
            self.stdout.write('Press Enter to keep a value; use - to clear optional text.')
            self.persist(self.collect(meeting), meeting)

    def delete(self):
        meeting = self.select()
        if meeting and input(f'Delete "{meeting.title}"? (y/N): ').lower() == 'y':
            meeting.delete()
            self.stdout.write(self.style.SUCCESS('Meeting deleted.'))

    def change_status(self):
        meeting = self.select()
        if meeting:
            status = input('New status (Scheduled/Completed/Cancelled): ').strip().capitalize()
            self.persist({'status': status}, meeting)
