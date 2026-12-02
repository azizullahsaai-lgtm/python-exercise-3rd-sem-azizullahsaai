from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from .models import Meeting
from .services import search_meetings, statistics, serialize

# Read-only JSON endpoints; mutations are handled by the Python console or Django admin.
@require_http_methods(['GET'])
def dashboard(request):
    return JsonResponse({'system': 'Meeting Management System', 'statistics': statistics(),
        'recent_meetings': [serialize(m) for m in Meeting.objects.order_by('-created_at', '-id')[:5]],
        'endpoints': {'list': '/meetings/', 'search': '/meetings/?q=project',
                      'filter': '/meetings/?status=Scheduled', 'detail': '/meetings/1/', 'admin': '/admin/'}})

@require_http_methods(['GET'])
def meeting_list(request):
    status = request.GET.get('status', '')
    if status and status not in Meeting.Status.values:
        return JsonResponse({'error': 'Invalid meeting status.'}, status=400)
    meetings = search_meetings(request.GET.get('q', '').strip(), status)
    return JsonResponse({'meetings': [serialize(m) for m in meetings]})

@require_http_methods(['GET'])
def meeting_detail(request, pk):
    meeting = Meeting.objects.filter(pk=pk).first()
    if meeting is None:
        return JsonResponse({'error': 'Meeting not found.'}, status=404)
    return JsonResponse(serialize(meeting))
