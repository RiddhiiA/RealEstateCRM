from django.shortcuts import render,redirect
from .forms import SignupForm
from django.contrib.auth import login,logout
from django.contrib.auth.forms import AuthenticationForm
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required


def home(request):
    if request.user.is_authenticated:
        return HttpResponse(
            f"Logged in as {request.user.username}"
        )
    return HttpResponse("Not Logged In")

def signup_view(request):
    if request.method == 'POST':
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(
                form.cleaned_data['password']
            )
            user.save()
            return redirect('/login')
    else:
        form = SignupForm()
    return render(
        request,
        'signup.html',
        {'form': form}
    )

def login_view(request):

    if request.method == 'POST':

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(request, user)
            if user.role == 'ADMIN':
                return redirect('admin_dashboard')
            elif user.role == 'EMPLOYEE':
                return redirect('employee_dashboard')
            else:
                return redirect('customer_dashboard')
    else:
        form = AuthenticationForm()

    return render(
        request,
        'login.html',
        {'form': form}
    )
    
def logout_view(request):
    logout(request)
    return redirect('/login')

@login_required
def admin_dashboard(request):

    if request.user.role != "ADMIN":
        return redirect("login")

    return render(
        request,
        "admin_dashboard.html"
    )

@login_required
def employee_dashboard(request):

    if request.user.role != "EMPLOYEE":
        return redirect("login")

    return render(
        request,
        "employee_dashboard.html"
    )

@login_required
def customer_dashboard(request):

    if request.user.role != "CUSTOMER":
        return redirect("login")

    return render(
        request,
        "customer-dashboard.html"
    )