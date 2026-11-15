from django.urls import path
from .views import (
    EnrollCourseAPIView,
    MarkLessonCompleteAPIView,
    CompleteLabAPIView,
    SubmitLabTaskAPIView,
    RevealLabHintAPIView,
    ToggleBookmarkAPIView,
    SaveLessonNotesAPIView,
)

urlpatterns = [
    path('enroll/<int:course_id>/', EnrollCourseAPIView.as_view(), name='api_enroll'),
    path('lessons/<int:lesson_id>/complete/', MarkLessonCompleteAPIView.as_view(), name='api_lesson_complete'),
    path('lessons/<int:lesson_id>/bookmark/', ToggleBookmarkAPIView.as_view(), name='api_lesson_bookmark'),
    path('lessons/<int:lesson_id>/notes/', SaveLessonNotesAPIView.as_view(), name='api_lesson_notes'),
    path('labs/<slug:slug>/complete/', CompleteLabAPIView.as_view(), name='api_lab_complete'),
    path('labs/<slug:slug>/submit-task/', SubmitLabTaskAPIView.as_view(), name='api_lab_submit_task'),
    path('labs/<slug:slug>/reveal-hint/', RevealLabHintAPIView.as_view(), name='api_lab_reveal_hint'),
]
