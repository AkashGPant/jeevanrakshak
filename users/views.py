from django.shortcuts import render, redirect
from .forms import SignUpForm
from django.contrib.auth.views import LoginView
from django.contrib.auth import login
from django.contrib import messages
from django.urls import reverse_lazy


def signup(request):
    """Handles new user signups."""
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = SignUpForm()
    return render(request, 'users/signup.html', {'form': form})


class CustomLoginView(LoginView):
    """Custom Login View to restrict login by role."""
    role = None  

    def form_valid(self, form):
        user = form.get_user()
        if self.role and user.role != self.role:
            messages.error(self.request, f"Only {self.role.title()}s can log in here.")
            return redirect(self.request.path)  
        login(self.request, user)
        return redirect(reverse_lazy('dashboard'))
