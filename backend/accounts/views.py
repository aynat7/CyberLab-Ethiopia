from django.shortcuts import render, redirect
from django.contrib.auth import login as auth_login, logout as auth_logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import StudentRegistrationForm, CyberLabLoginForm


def register_view(request):
    if request.user.is_authenticated:
        return redirect('student_dashboard' if request.user.is_student else 'admin_dashboard')

    if request.method == 'POST':
        form = StudentRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            auth_login(request, user)
            messages.success(request, f'Welcome to CyberLab Ethiopia, {user.first_name or user.username}!')
            return redirect('student_dashboard')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = StudentRegistrationForm()

    return render(request, 'accounts/register.html', {'form': form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect('admin_dashboard' if request.user.is_platform_admin else 'student_dashboard')

    if request.method == 'POST':
        form = CyberLabLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            messages.success(request, f'Welcome back, {user.first_name or user.username}!')
            next_url = request.GET.get('next')
            if next_url:
                return redirect(next_url)
            return redirect('admin_dashboard' if user.is_platform_admin else 'student_dashboard')
        else:
            messages.error(request, 'Invalid username or password.')
    else:
        form = CyberLabLoginForm()

    return render(request, 'accounts/login.html', {'form': form})


@login_required
def logout_view(request):
    auth_logout(request)
    messages.info(request, 'You have been successfully logged out.')
    return redirect('home')
