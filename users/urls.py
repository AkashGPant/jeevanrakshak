from django.urls import path
from django.contrib.auth import views as auth_views
from .views import signup, CustomLoginView

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='users/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('signup/', signup, name='signup'),

    path('student-login/', CustomLoginView.as_view(template_name='users/student_login.html', role='student'), name='student_login'),
    path('teacher-login/', CustomLoginView.as_view(template_name='users/teacher_login.html', role='teacher'), name='teacher_login'),
    path('admin-login/', CustomLoginView.as_view(template_name='users/admin_login.html', role='admin'), name='admin_login'),
]
