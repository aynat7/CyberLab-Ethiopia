from django.urls import path
from .views import EnrollCourseAPIView, MarkLessonCompleteAPIView, CompleteLabAPIView

urlpatterns = [
    path('enroll/<int:course_id>/', EnrollCourseAPIView.as_view(), name='api_enroll'),
    path('lessons/<int:lesson_id>/complete/', MarkLessonCompleteAPIView.as_view(), name='api_lesson_complete'),
    path('labs/<slug:slug>/complete/', CompleteLabAPIView.as_view(), name='api_lab_complete'),
]
