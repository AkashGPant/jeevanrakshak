from django.contrib import admin
from django.urls import path, include
from dashboard.views import dashboard_redirect, student_dashboard, teacher_dashboard, admin_dashboard
from django.shortcuts import redirect

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: redirect('/login/')),  # Home → login
    path('', include('users.urls')),

    # Role-specific dashboards
    path('dashboard/', dashboard_redirect, name="dashboard"),
    path('student-dashboard/', student_dashboard, name="student_dashboard"),
    path('teacher-dashboard/', teacher_dashboard, name="teacher_dashboard"),
    path('admin-dashboard/', admin_dashboard, name="admin_dashboard"),
]
