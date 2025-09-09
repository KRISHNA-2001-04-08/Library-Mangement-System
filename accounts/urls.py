from django.urls import path
from django.shortcuts import redirect
from .views import signup_view, login_view, logout_view, home_view, admin_dashboard, add_book, edit_book, delete_book

def root_redirect(request):
    return redirect('login')   # or 'home'

urlpatterns = [
    path("", root_redirect),   # root URL redirects
    path("signup/", signup_view, name="signup"),
    path("login/", login_view, name="login"),
    path("logout/", logout_view, name="logout"),
    path("home/", home_view, name="home"),
    path("admin-dashboard/", admin_dashboard, name="admin_dashboard"),

    path("add-book/", add_book, name="add_book"),
    path("edit-book/<int:book_id>/", edit_book, name="edit_book"),
    path("delete-book/<int:book_id>/", delete_book, name="delete_book"),
  # ✅ just added this line
]


