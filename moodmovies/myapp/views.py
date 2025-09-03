from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required

# Home page
def index(request):
    return render(request, 'myapp/index.html')

# Admin page
@login_required
def admin_page(request):
    if not request.user.is_superuser:
        messages.error(request, "You are not authorized to view this page.")
        return redirect('login')
    
    users = User.objects.all()  # Fetch all users
    messages.info(request, "Admin Dashboard loaded successfully.")  # Info message
    return render(request, 'myapp/admin.html', {'users': users}) 

# Signup
def signup_view(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists!")
            return redirect('signup')

        User.objects.create_user(username=username, email=email, password=password)
        messages.success(request, "Signup successful! Please log in.")
        return redirect('login')

    return render(request, "myapp/signup.html")

# Login
def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)
        if user is not None:
            if user.is_active:  # check if user is active
                login(request, user)
                messages.success(request, "Login successful!")

                # Redirect based on role
                if user.is_superuser:  # admin
                    messages.info(request, f"Welcome Admin {user.username}!")
                    return redirect('adminpage')
                else:  # normal user
                    messages.info(request, f"Welcome {user.username}!")
                    return redirect('index')
            else:
                messages.error(request, "Your account has been blocked. Contact admin.")
                return redirect('login')
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')

    return render(request, "myapp/login.html")

# Block user
@login_required
def block_user(request, user_id):
    if not request.user.is_superuser:
        messages.error(request, "Unauthorized access!")
        return redirect('index')
    
    try:
        user = User.objects.get(id=user_id)
        if user.is_superuser:
            messages.error(request, "Cannot block another admin!")
        else:
            user.is_active = False
            user.save()
            messages.success(request, f"{user.username} has been blocked.")
    except User.DoesNotExist:
        messages.error(request, "User not found!")

    return redirect('adminpage')

# Unblock user
@login_required
def unblock_user(request, user_id):
    if not request.user.is_superuser:
        messages.error(request, "Unauthorized access!")
        return redirect('index')
    
    try:
        user = User.objects.get(id=user_id)
        user.is_active = True
        user.save()
        messages.success(request, f"{user.username} has been unblocked.")
    except User.DoesNotExist:
        messages.error(request, "User not found!")

    return redirect('adminpage')
