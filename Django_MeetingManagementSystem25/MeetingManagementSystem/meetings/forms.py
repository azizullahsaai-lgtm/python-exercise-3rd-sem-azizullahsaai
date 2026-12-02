from django import forms
from .models import Meeting

class MeetingForm(forms.ModelForm):
    class Meta:
        model = Meeting
        fields = ['title', 'organizer', 'participants', 'date', 'time', 'location', 'description', 'status']
