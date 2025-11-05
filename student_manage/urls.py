
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("show/", views.list_student, name="show"),
    path("update/<int:id>", views.update_student, name="update"),
    path("delete/<int:id>", views.delete_student, name="delete"),
    path("add/", views.add_student, name="add"),
    path("search_student/", views.search_student, name="search"),
    path("signup/", views.signup_user, name="signup"),
    path("logout/", views.logout_user, name="logout"),
    path("login/", views.login_user, name="login"),
]
