from .models import Notification, StudentActivity


def create_notification(user, notification_type, title, message, target_url=''):
    return Notification.objects.create(
        user=user,
        notification_type=notification_type,
        title=title,
        message=message,
        target_url=target_url,
        is_read=False
    )


def record_student_activity(user, activity_type, title, description='', target_url=''):
    return StudentActivity.objects.create(
        user=user,
        activity_type=activity_type,
        title=title,
        description=description,
        target_url=target_url
    )


def log_learning_event(user, event_type, title, message, target_url=''):
    """
    Convenience helper that creates both a notification for the student
    and appends a timeline entry to their activity history.
    """
    # Map event types to activity types
    type_map = {
        Notification.TYPE_ENROLLMENT: StudentActivity.TYPE_ENROLLMENT,
        Notification.TYPE_LESSON_COMPLETED: StudentActivity.TYPE_LESSON,
        Notification.TYPE_QUIZ_RESULT: StudentActivity.TYPE_QUIZ,
        Notification.TYPE_LAB_COMPLETED: StudentActivity.TYPE_LAB,
        Notification.TYPE_ACHIEVEMENT: StudentActivity.TYPE_ACHIEVEMENT,
    }

    notif = create_notification(user, event_type, title, message, target_url)
    act_type = type_map.get(event_type, StudentActivity.TYPE_LESSON)
    act = record_student_activity(user, act_type, title, message, target_url)
    return notif, act

