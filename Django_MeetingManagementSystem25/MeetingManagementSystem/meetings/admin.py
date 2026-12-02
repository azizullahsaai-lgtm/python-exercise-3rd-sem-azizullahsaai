from django.contrib import admin
from .models import Meeting

@admin.register(Meeting)
class MeetingAdmin(admin.ModelAdmin):
    list_display = ('title', 'organizer', 'date', 'time', 'location', 'status')
    search_fields = ('title', 'organizer', 'location', 'participants')
    list_filter = ('status', 'date')
    readonly_fields = ('created_at',)
    list_per_page = 15

admin.site.site_header = 'Meeting Management System'
admin.site.site_title = 'Meeting Manager'
admin.site.index_title = 'Manage meetings'
