

from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import render, get_object_or_404  # Import get_object_or_404
from .models import Student
from .forms import StudentInfoForm
from .forms import SignupForm
from .forms import LoginForm
from django.db.models import Q
# from django.contrib.auth.forms import signup_user
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import logout, authenticate, login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required


# Create your views here.

@login_required
def list_student(request):
    student = Student.objects.all()
    return render(request, "crud/list_student.html", {"student": student})


@login_required
def update_student(request, id):
    # Retrieve the student object first (use get_object_or_404 for robustness)
    student = get_object_or_404(Student, pk=id)

    if request.method == "POST":
        # Handle form submission and update (POST request)
        fm = StudentInfoForm(request.POST, instance=student)

        if fm.is_valid():
            fm.save()
            return HttpResponseRedirect("/")  # SUCCESS: Redirect to list view

        # If POST is NOT valid, execution continues below,
        # and the form with errors is rendered.

    else:
        # Handle form display (GET request)
        # Create the form, pre-filled with the existing student data
        fm = StudentInfoForm(instance=student)

    # This return statement is executed in three scenarios:
    # 1. Initial GET request (displays form).
    # 2. POST request where validation failed (re-displays form with errors).
    # 3. (If you had no 'else') The default behavior after the POST block.
    return render(request, "crud/update_student.html", {"form": fm})


@login_required
def delete_student(request, id):
    if request.method == "POST":
        student = Student.objects.get(pk=id)
        student.delete()
        return HttpResponseRedirect("/")


@login_required
def add_student(request):

    if request.method == "POST":
        fm = StudentInfoForm(request.POST)

        if fm.is_valid():
            fm.save()
            return HttpResponseRedirect("/")
    else:
        fm = StudentInfoForm()
    return render(request, "crud/add.html", {"form": fm})


# @login_required
def search_student(request):
    if request.method == "POST":
        search = request.POST.get("output")
        student = Student.objects.all()
        std = None
        if search:
            std = student.filter(
                Q(fname__icontains=search) |
                Q(lname__icontains=search) |
                Q(email__icontains=search) |
                Q(branch__icontains=search))
        return render(request, "crud/list_student.html", {"student": std})
    else:
        return HttpResponse("An error occured")


def home(request):
    return render(request, 'crud/home.html')


def signup_user(request):
    if not request.user.is_authenticated:
        if request.method == 'POST':
            form = SignupForm(request.POST)
            if form.is_valid():
                form.save()
                return HttpResponseRedirect('/')
        else:
            form = SignupForm()
        return render(request, 'crud/signup.html', {'form': form})
    else:
        return HttpResponseRedirect('/')


@login_required
def logout_user(request):
    logout(request)
    return HttpResponseRedirect('/')


def login_user(request):
    if not request.user.is_authenticated:
        if request.method == 'POST':
            form = LoginForm(request=request, data=request.POST)
            if form.is_valid():
                uname = form.cleaned_data['username']
                upass = form.cleaned_data['password']
                user = authenticate(username=uname, password=upass)
                messages.success(
                    request, 'Congratulation!! You have logged in.')
                if user is not None:
                    login(request, user)
                    return HttpResponseRedirect('/')
        else:
            form = LoginForm()
        return render(request, 'crud/login.html', {'form': form})
    else:
        return HttpResponseRedirect('/')
