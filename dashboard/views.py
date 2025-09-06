from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from modules.models import Module, Progress
from users.models import User

@login_required
def dashboard_view(request):
    if request.user.role == 'student':
        modules = Module.objects.all()
        progress = Progress.objects.filter(student=request.user)
        return render(request, "dashboard/student.html", {"modules": modules, "progress": progress})
    elif request.user.role == 'teacher':
        students = User.objects.filter(role="student")
        return render(request, "dashboard/teacher.html", {"students": students})
    elif request.user.role == 'admin':
        progress = Progress.objects.all()
        return render(request, "dashboard/admin.html", {"progress": progress})
