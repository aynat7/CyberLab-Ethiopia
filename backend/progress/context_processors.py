from .models import Notification


def notifications_context(request):
    """
    Context processor injecting real unread notification counts and latest previews
    into all templates across CyberLab Ethiopia.
    """
    if request.user.is_authenticated:
        qs = Notification.objects.filter(user=request.user)
        unread_count = qs.filter(is_read=False).count()
        recent_notifications = qs[:5]
        return {
            'unread_notifications_count': unread_count,
            'navbar_notifications': recent_notifications,
        }
    return {
        'unread_notifications_count': 0,
        'navbar_notifications': [],
    }

