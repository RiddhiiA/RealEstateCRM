from django.shortcuts import render,redirect
from .forms import EditProfileForm, SignupForm
from django.contrib.auth import login,logout,update_session_auth_hash
from django.contrib.auth.forms import AuthenticationForm,PasswordChangeForm
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from properties.models import Property
from wishlist.models import Wishlist

@login_required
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
    
@login_required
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

    total_properties = Property.objects.count()

    wishlist_count = Wishlist.objects.filter(
        customer=request.user
    ).count()

    recent_properties = Property.objects.order_by(
        '-created_at'
    )[:5]
    
    
    context = {
        'total_properties': total_properties,
        'wishlist_count': wishlist_count,
        'recent_properties': recent_properties,
    }

    return render(
        request,
        'customer-dashboard.html',
        context
    
    )
    
@login_required
def my_profile(request):

    return render(
        request,
        'my_profile.html',
        {
            'user': request.user
        }
    )

@login_required
def edit_profile(request):

    if request.method == 'POST':

        form = EditProfileForm(
            request.POST,
            instance=request.user
        )

        if form.is_valid():

            form.save()

            return redirect('my_profile')

    else:

        form = EditProfileForm(
            instance=request.user
        )

    return render(
        request,
        'edit_profile.html',
        {
            'form': form
        }
    )
    

@login_required
def change_password(request):

    if request.method == 'POST':

        form = PasswordChangeForm(
            request.user,
            request.POST
        )

        if form.is_valid():

            user = form.save()
            # #Django refreshes the current session using the new password hash.

            update_session_auth_hash(
                request,
                user
            )

            return redirect('my_profile')

        else:
            print(form.errors)

    else:

        form = PasswordChangeForm(request.user)

    return render(
        request,
        'change_password.html',
        {
            'form': form
        }
    )