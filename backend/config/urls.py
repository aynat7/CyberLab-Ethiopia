from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from accounts.views import register_view, login_view, logout_view
from courses.views import course_list_view, course_detail_view, lesson_view, enroll_course_view
from quizzes.views import quiz_detail_view, take_quiz_view
from labs.views import lab_list_view, lab_detail_view, complete_lab_view
from progress.views import home_view, about_view, contact_view, student_dashboard_view, admin_dashboard_view

urlpatterns = [
    path('django-admin/', admin.site.urls),

    # Public Pages
    path('', home_view, name='home'),
    path('about/', about_view, name='about'),
    path('contact/', contact_view, name='contact'),

    # Authentication
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),

    # Dashboards
    path('dashboard/', student_dashboard_view, name='student_dashboard'),
    path('admin-portal/', admin_dashboard_view, name='admin_dashboard'),

    # Courses
    path('courses/', course_list_view, name='course_list'),
    path('courses/<slug:slug>/', course_detail_view, name='course_detail'),
    path('courses/<slug:slug>/enroll/', enroll_course_view, name='enroll_course'),
    path('courses/<slug:course_slug>/lessons/<int:lesson_id>/', lesson_view, name='lesson_view'),

    # Quizzes
    path('quizzes/<int:quiz_id>/', quiz_detail_view, name='quiz_detail'),
    path('quizzes/<int:quiz_id>/take/', take_quiz_view, name='take_quiz'),

    # Interactive Labs
    path('labs/', lab_list_view, name='lab_list'),
    path('labs/<slug:slug>/', lab_detail_view, name='lab_detail'),
    path('labs/<slug:slug>/complete/', complete_lab_view, name='complete_lab'),

    # REST Framework APIs
    path('api/', include('api.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
