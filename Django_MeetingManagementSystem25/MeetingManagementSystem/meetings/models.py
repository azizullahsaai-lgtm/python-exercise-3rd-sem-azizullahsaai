from django.db import models

class Meeting(models.Model):
    class Status(models.TextChoices):
        SCHEDULED = 'Scheduled', 'Scheduled'
        COMPLETED = 'Completed', 'Completed'
        CANCELLED = 'Cancelled', 'Cancelled'

    title = models.CharField(max_length=200)
    organizer = models.CharField(max_length=100)
    participants = models.TextField(blank=True)
    date = models.DateField()
    time = models.TimeField()
    location = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.SCHEDULED)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['date', 'time', 'id']
        constraints = [models.CheckConstraint(condition=models.Q(status__in=['Scheduled', 'Completed', 'Cancelled']), name='valid_meeting_status')]

    def __str__(self):
        return self.title
