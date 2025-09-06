from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from modules.models import Module, Progress
from users.models import User

@login_required
def dashboard_redirect(request):
    """Redirect user to their role-specific dashboard."""
    if request.user.role == 'student':
        return redirect('student_dashboard')
    elif request.user.role == 'teacher':
        return redirect('teacher_dashboard')
    elif request.user.role == 'admin':
        return redirect('admin_dashboard')
    return redirect('login')

@login_required
def student_dashboard(request):
    modules = Module.objects.all()
    progress = Progress.objects.filter(student=request.user)
    return render(request, "dashboard/student.html", {"modules": modules, "progress": progress})

@login_required
def teacher_dashboard(request):
    students = User.objects.filter(role="student")
    return render(request, "dashboard/teacher.html", {"students": students})

@login_required
def admin_dashboard(request):
    progress = Progress.objects.all()
    return render(request, "dashboard/admin.html", {"progress": progress})
