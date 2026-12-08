from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from accounts.views import (
    register_view, login_view, logout_view,
    profile_view, update_profile_view, change_password_view, update_settings_view,
    password_reset_view
)
from courses.views import course_list_view, course_detail_view, lesson_view, enroll_course_view
from courses.search_views import global_search_view, search_suggestions_api, clear_search_history_view
from quizzes.views import quiz_detail_view, take_quiz_view, quiz_result_view
from labs.views import lab_list_view, lab_detail_view, lab_workspace_view, reset_lab_view, complete_lab_view
from progress.views import (
    home_view, about_view, contact_view, student_dashboard_view,
    notifications_view, mark_notification_read, mark_all_notifications_read,
    delete_notification, clear_read_notifications, activity_timeline_view,
    faq_view, learning_paths_view
)
from progress.admin_portal_views import (
    admin_portal_view,
    admin_toggle_user_status,
    admin_change_user_role,
    admin_user_detail_json,
    admin_create_course,
    admin_toggle_course_publish,
    admin_delete_course,
    admin_create_category,
    admin_create_lab,
    admin_toggle_lab_publish,
    admin_add_lab_task,
    admin_create_quiz,
    admin_add_quiz_question,
    admin_toggle_feedback_read,
    admin_delete_feedback,
)
from courses.lesson_admin_views import (
    admin_course_curriculum_view,
    admin_create_module_view,
    admin_edit_module_view,
    admin_delete_module_view,
    admin_reorder_module_view,
    admin_lesson_editor_view,
    admin_delete_lesson_view,
    admin_toggle_lesson_publish_view,
    admin_reorder_lesson_view,
)

admin.site.site_header = "CyberLab Ethiopia Administration"
admin.site.site_title = "CyberLab Admin Portal"
admin.site.index_title = "CyberLab Control Panel"

urlpatterns = [
    path('django-admin/', admin.site.urls),

    # Public Pages
    path('', home_view, name='home'),
    path('about/', about_view, name='about'),
    path('contact/', contact_view, name='contact'),
    path('faq/', faq_view, name='faq'),
    path('learning-paths/', learning_paths_view, name='learning_paths'),

    # Authentication & Profile
    path('register/', register_view, name='register'),
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('password-reset/', password_reset_view, name='password_reset'),
    path('profile/', profile_view, name='profile'),
    path('profile/update/', update_profile_view, name='update_profile'),
    path('profile/password/', change_password_view, name='change_password'),
    path('profile/settings/', update_settings_view, name='update_settings'),

    # Notifications & Learning Activity
    path('notifications/', notifications_view, name='notifications'),
    path('notifications/<int:notification_id>/read/', mark_notification_read, name='mark_notification_read'),
    path('notifications/mark-all-read/', mark_all_notifications_read, name='mark_all_notifications_read'),
    path('notifications/<int:notification_id>/delete/', delete_notification, name='delete_notification'),
    path('notifications/clear-read/', clear_read_notifications, name='clear_read_notifications'),
    path('activity/', activity_timeline_view, name='activity_timeline'),

    # Global Search Engine
    path('search/', global_search_view, name='global_search'),
    path('search/suggestions/', search_suggestions_api, name='search_suggestions_api'),
    path('search/history/clear/', clear_search_history_view, name='clear_search_history'),

    # Dashboards & Admin Portal
    path('dashboard/', student_dashboard_view, name='student_dashboard'),
    path('admin-portal/', admin_portal_view, name='admin_dashboard'),
    path('admin-portal/users/<int:user_id>/toggle-status/', admin_toggle_user_status, name='admin_toggle_user_status'),
    path('admin-portal/users/<int:user_id>/change-role/', admin_change_user_role, name='admin_change_user_role'),
    path('admin-portal/users/<int:user_id>/detail/', admin_user_detail_json, name='admin_user_detail_json'),
    path('admin-portal/courses/create/', admin_create_course, name='admin_create_course'),
    path('admin-portal/courses/<int:course_id>/toggle-publish/', admin_toggle_course_publish, name='admin_toggle_course_publish'),
    path('admin-portal/courses/<int:course_id>/delete/', admin_delete_course, name='admin_delete_course'),
    path('admin-portal/courses/<int:course_id>/curriculum/', admin_course_curriculum_view, name='admin_course_curriculum'),
    path('admin-portal/courses/<int:course_id>/modules/create/', admin_create_module_view, name='admin_create_module'),
    path('admin-portal/modules/<int:module_id>/edit/', admin_edit_module_view, name='admin_edit_module'),
    path('admin-portal/modules/<int:module_id>/delete/', admin_delete_module_view, name='admin_delete_module'),
    path('admin-portal/modules/<int:module_id>/reorder/<str:direction>/', admin_reorder_module_view, name='admin_reorder_module'),
    path('admin-portal/courses/<int:course_id>/lessons/create/', admin_lesson_editor_view, name='admin_create_lesson'),
    path('admin-portal/lessons/<int:lesson_id>/edit/', admin_lesson_editor_view, name='admin_edit_lesson'),
    path('admin-portal/lessons/<int:lesson_id>/delete/', admin_delete_lesson_view, name='admin_delete_lesson'),
    path('admin-portal/lessons/<int:lesson_id>/toggle-publish/', admin_toggle_lesson_publish_view, name='admin_toggle_lesson_publish'),
    path('admin-portal/lessons/<int:lesson_id>/reorder/<str:direction>/', admin_reorder_lesson_view, name='admin_reorder_lesson'),
    path('admin-portal/categories/create/', admin_create_category, name='admin_create_category'),
    path('admin-portal/labs/create/', admin_create_lab, name='admin_create_lab'),
    path('admin-portal/labs/<int:lab_id>/toggle-publish/', admin_toggle_lab_publish, name='admin_toggle_lab_publish'),
    path('admin-portal/labs/<int:lab_id>/add-task/', admin_add_lab_task, name='admin_add_lab_task'),
    path('admin-portal/quizzes/create/', admin_create_quiz, name='admin_create_quiz'),
    path('admin-portal/quizzes/<int:quiz_id>/add-question/', admin_add_quiz_question, name='admin_add_quiz_question'),
    path('admin-portal/feedback/<int:feedback_id>/toggle-read/', admin_toggle_feedback_read, name='admin_toggle_feedback_read'),
    path('admin-portal/feedback/<int:feedback_id>/delete/', admin_delete_feedback, name='admin_delete_feedback'),

    # Courses
    path('courses/', course_list_view, name='course_list'),
    path('courses/<slug:slug>/', course_detail_view, name='course_detail'),
    path('courses/<slug:slug>/enroll/', enroll_course_view, name='enroll_course'),
    path('courses/<slug:course_slug>/lessons/<int:lesson_id>/', lesson_view, name='lesson_view'),

    # Quizzes
    path('quizzes/<int:quiz_id>/', quiz_detail_view, name='quiz_detail'),
    path('quizzes/<int:quiz_id>/take/', take_quiz_view, name='take_quiz'),
    path('quizzes/<int:quiz_id>/results/<int:attempt_id>/', quiz_result_view, name='quiz_result'),

    # Interactive Labs
    path('labs/', lab_list_view, name='lab_list'),
    path('labs/<slug:slug>/', lab_detail_view, name='lab_detail'),
    path('labs/<slug:slug>/workspace/', lab_workspace_view, name='lab_workspace'),
    path('labs/<slug:slug>/reset/', reset_lab_view, name='reset_lab'),
    path('labs/<slug:slug>/complete/', complete_lab_view, name='complete_lab'),

    # REST Framework APIs
    path('api/', include('api.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
