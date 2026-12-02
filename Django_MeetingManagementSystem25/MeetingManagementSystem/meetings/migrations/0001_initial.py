from django.db import migrations, models

class Migration(migrations.Migration):
    initial = True
    dependencies = []
    operations = [
        migrations.CreateModel(name='Meeting', fields=[
            ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
            ('title', models.CharField(max_length=200)),
            ('organizer', models.CharField(max_length=100)),
            ('participants', models.TextField(blank=True)),
            ('date', models.DateField()), ('time', models.TimeField()),
            ('location', models.CharField(max_length=200)),
            ('description', models.TextField(blank=True)),
            ('status', models.CharField(choices=[('Scheduled', 'Scheduled'), ('Completed', 'Completed'), ('Cancelled', 'Cancelled')], default='Scheduled', max_length=20)),
            ('created_at', models.DateTimeField(auto_now_add=True)),
        ], options={'ordering': ['date', 'time', 'id']}),
        migrations.AddConstraint(model_name='meeting', constraint=models.CheckConstraint(condition=models.Q(status__in=['Scheduled', 'Completed', 'Cancelled']), name='valid_meeting_status')),
    ]
