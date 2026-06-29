from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from django.core.paginator import Paginator
from django.db.models import Q
from .models import CustomUser
from .decorators import role_required
from .forms import UserRegistrationForm, UserManagementForm
from django.shortcuts import get_object_or_404

def register(request):
    """
    User Registration
    """

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":
        form = UserRegistrationForm(request.POST, request.FILES)

        if form.is_valid():
            user = form.save()

            messages.success(
                request,
                f"Account created successfully for {user.username}. Please login."
            )

            return redirect("login")

        messages.error(
            request,
            "Please correct the errors below."
        )

    else:
        form = UserRegistrationForm()

    return render(
        request,
        "accounts/register.html",
        {
            "form": form,
        },
    )


def login_view(request):
    """
    User Login
    """

    if request.user.is_authenticated:
        return redirect("dashboard")

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password,
        )

        if user is not None:

            login(request, user)

            messages.success(
                request,
                f"Welcome, {user.full_name}!"
            )

            return redirect("dashboard")

        messages.error(
            request,
            "Invalid username or password."
        )

    return render(
        request,
        "accounts/login.html"
    )


@login_required
def logout_view(request):
    """
    User Logout
    """

    logout(request)

    messages.success(
        request,
        "You have been logged out successfully."
    )

    return redirect("login")


@login_required
def profile(request):
    """
    User Profile
    """

    return render(
        request,
        "accounts/profile.html",
        {
            "user": request.user,
        },
    )


@login_required
def dashboard(request):
    return redirect("dashboard")

@login_required
@role_required(["ADMIN", "MANAGER"])
def user_list(request):

    users = CustomUser.objects.all().order_by("full_name")

    search = request.GET.get("search", "")

    if search:

        users = users.filter(

            Q(full_name__icontains=search)

            | Q(username__icontains=search)

            | Q(email__icontains=search)

        )

    paginator = Paginator(users, 10)

    page = request.GET.get("page")

    page_obj = paginator.get_page(page)

    return render(

        request,

        "accounts/user_list.html",

        {

            "users": page_obj,

            "page_obj": page_obj,

            "search": search,

        },

    )
@login_required
@role_required(["ADMIN", "MANAGER"])
def user_create(request):

    if request.method == "POST":

        form = UserManagementForm(
            request.POST,
            request.FILES,
        )

        # ==========================
        # Manager can create Employee only
        # ==========================

        if request.user.role == "MANAGER":

            form.fields["role"].choices = [
                ("EMPLOYEE", "Employee")
            ]

        if form.is_valid():

            user = form.save(commit=False)

            if request.user.role == "MANAGER":

                user.role = "EMPLOYEE"

            user.save()

            messages.success(
                request,
                f"{user.full_name} created successfully."
            )

            return redirect("user_list")

    else:

        form = UserManagementForm()

        if request.user.role == "MANAGER":

            form.fields["role"].choices = [
                ("EMPLOYEE", "Employee")
            ]

    return render(

        request,

        "accounts/user_form.html",

        {

            "form": form,

            "title": "Create User",

        },

    )
@login_required
@role_required(["ADMIN", "MANAGER"])
def user_update(request, pk):

    user = get_object_or_404(
        CustomUser,
        pk=pk,
    )

    # ==========================
    # Permission Check
    # ==========================

    if request.user.role == "MANAGER":

        if user.role != "EMPLOYEE":

            messages.error(
                request,
                "You can edit only employees."
            )

            return redirect("user_list")

    if request.method == "POST":

        form = UserManagementForm(
            request.POST,
            request.FILES,
            instance=user,
        )

        if request.user.role == "MANAGER":

            form.fields["role"].choices = [
                ("EMPLOYEE", "Employee")
            ]

        if form.is_valid():

            updated_user = form.save(commit=False)

            if request.user.role == "MANAGER":

                updated_user.role = "EMPLOYEE"

            updated_user.save()

            messages.success(
                request,
                "User updated successfully."
            )

            return redirect("user_list")

    else:

        form = UserManagementForm(
            instance=user,
        )

        if request.user.role == "MANAGER":

            form.fields["role"].choices = [
                ("EMPLOYEE", "Employee")
            ]

    return render(

        request,

        "accounts/user_form.html",

        {

            "form": form,

            "title": "Update User",

        },

    )
@login_required
@role_required(["ADMIN", "MANAGER"])
def user_delete(request, pk):

    user = get_object_or_404(
        CustomUser,
        pk=pk,
    )

    # ==========================
    # Permission Check
    # ==========================

    if request.user.role == "MANAGER":

        if user.role != "EMPLOYEE":

            messages.error(
                request,
                "You can delete only employees."
            )

            return redirect("user_list")

    # Prevent deleting yourself

    if user == request.user:

        messages.error(
            request,
            "You cannot delete your own account."
        )

        return redirect("user_list")

    if request.method == "POST":

        user.delete()

        messages.success(
            request,
            "User deleted successfully."
        )

        return redirect("user_list")

    return render(

        request,

        "accounts/user_confirm_delete.html",

        {

            "user_obj": user,

        },

    )