from django.contrib.auth import views as auth_views
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout
from django.shortcuts import render, redirect

from .forms import SignUpForm, LoginForm

def login_view(request):
    if request.method == "POST":
        form = LoginForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            print(f"dasadasdsadsasadsadasdasdasdasdasdsadsdasdasdsa, {user}")
            return redirect("core:index")
    else:
        form = LoginForm()

    return render(request, "accounts/login.html", {
        "form": form
    })

def sign_up(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)

        if form.is_valid():
            form.save()
            print("USER CREATED:")
            return redirect("core:index")
    else:
        form = SignUpForm()

    return render(request, "accounts/signup.html", {
        "form": form
    })


@login_required
def logout_view(reuqest):
    logout(reuqest)
    return redirect("core:index")

