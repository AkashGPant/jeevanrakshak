from django.contrib import admin
from django.urls import path, include
from django.shortcuts import redirect
from dashboard.views import dashboard_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', lambda request: redirect('/login/')),  # Redirect homepage to login
    path('', include('users.urls')),
    path('dashboard/', dashboard_view, name="dashboard"),
]
