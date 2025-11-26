
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Profile

def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        role = request.POST.get("role")  # 'user' or 'centerowner'
        center = request.POST.get("center")  # 'balasore', 'bbsr', 'basta'

        if password != confirm_password:
            return render(request, "signup.html", {
                "error": "Passwords do not match",
                "username_value": username,
                "email_value": email,
                "role_value": role,
                "center_value": center,
            })

        # mandatory condition: password must contain 'coach@<username>'
        required_pattern = f"coach@{username}"
        if required_pattern not in password:
            return render(
                request,
                "signup.html",
                {
                    "error": f"Password must contain '{required_pattern}'",
                    "username_value": username,
                    "email_value": email,
                    "role_value": role,
                    "center_value": center,
                },
            )

        if not center:
            return render(
                request,
                "signup.html",
                {
                    "error": "Please select a center",
                    "username_value": username,
                    "email_value": email,
                    "role_value": role,
                    "center_value": center,
                },
            )

        if User.objects.filter(username=username).exists():
            return render(
                request,
                "signup.html",
                {
                    "error": "Username already taken",
                    "email_value": email,
                    "role_value": role,
                    "center_value": center,
                },
            )

        user = User.objects.create_user(username=username, email=email, password=password)
        Profile.objects.create(user=user, role=role or "user", center=center)

        # auto login after signup
        login(request, user)
        return redirect("home")

    return render(request, "signup.html")


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user:
            try:
                profile = user.profile
            except Profile.DoesNotExist:
                profile = None

            # only allow "user" role here
            if profile and profile.role == "centerowner":
                return render(
                    request,
                    "login.html",
                    {"error": "This account is a Center Owner. Please use the Center Owner login page."},
                )

            login(request, user)
            return redirect("home")
        else:
            return render(request, "login.html", {"error": "Invalid username or password"})

    return render(request, "login.html")


def center_login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user:
            try:
                profile = user.profile
            except Profile.DoesNotExist:
                profile = None

            # only allow centerowner role here
            if not profile or profile.role != "centerowner":
                return render(
                    request,
                    "center_login.html",
                    {"error": "This account is not a Center Owner. Please use the normal User login page."},
                )

            login(request, user)
            return redirect("home")
        else:
            return render(request, "center_login.html", {"error": "Invalid username or password"})

    return render(request, "center_login.html")


@login_required
def home_view(request):
    try:
        profile = request.user.profile
        role_code = profile.role
        center_label = profile.get_center_display()
    except Profile.DoesNotExist:
        role_code = "user"
        center_label = ""

    role_label = "User" if role_code == "user" else "Center Owner"

    context = {
        "role_code": role_code,
        "role_label": role_label,
        "center_label": center_label,
    }
    return render(request, "home.html", context)
