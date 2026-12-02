from django.db.models import Q, Count
from .models import Meeting
from .forms import MeetingForm

FIELDS = tuple(MeetingForm.Meta.fields)

def search_meetings(query='', status=''):
    meetings = Meeting.objects.all()
    if query:
        meetings = meetings.filter(Q(title__icontains=query) | Q(organizer__icontains=query) |
                                   Q(location__icontains=query) | Q(participants__icontains=query) |
                                   Q(status__icontains=query))
    if status:
        meetings = meetings.filter(status=status)
    return meetings

def statistics():
    return Meeting.objects.aggregate(total=Count('id'),
        scheduled=Count('id', filter=Q(status=Meeting.Status.SCHEDULED)),
        completed=Count('id', filter=Q(status=Meeting.Status.COMPLETED)),
        cancelled=Count('id', filter=Q(status=Meeting.Status.CANCELLED)))

def serialize(meeting):
    return {'id': meeting.pk, 'title': meeting.title, 'organizer': meeting.organizer,
            'participants': meeting.participants, 'date': meeting.date.isoformat(),
            'time': meeting.time.isoformat(timespec='minutes'), 'location': meeting.location,
            'description': meeting.description, 'status': meeting.status,
            'created_at': meeting.created_at.isoformat()}

def save_meeting(data, instance=None):
    values = {field: getattr(instance, field) for field in FIELDS} if instance else {'status': Meeting.Status.SCHEDULED}
    values.update(data)
    form = MeetingForm(values, instance=instance)
    if form.is_valid():
        return form.save(), None
    return None, dict(form.errors.items())
