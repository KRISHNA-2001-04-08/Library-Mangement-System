from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from .forms import SignupForm, LoginForm, BookForm
from .models import Book
from django.db.models import Q


# Signup
def signup_view(request):
    if request.method == "POST":
        form = SignupForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('home')
    else:
        form = SignupForm()
    return render(request, "signup.html", {"form": form})

# Login
def login_view(request):
    if request.method == "POST":
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            if user.is_superuser:
                return redirect('admin_dashboard')
            return redirect('home')
    else:
        form = LoginForm()
    return render(request, "login.html", {"form": form})

# Logout
def logout_view(request):
    logout(request)
    return redirect('login')

# User Dashboard
@login_required
def home_view(request):
    """
    User Home Page: Show all books in table and allow searching
    """
    query = request.GET.get("q")  # get search query from URL
    if query:
        # Filter books by title, genre, or author
        books = Book.objects.filter(
            Q(title__icontains=query) |
            Q(genre__icontains=query) |
            Q(author__icontains=query)
        )
    else:
        books = Book.objects.all()  # Show all books if no search query

    context = {
        "books": books,
        "query": query or ""
    }
    return render(request, "home.html", context)

# Admin Dashboard
@user_passes_test(lambda u: u.is_superuser)
def admin_dashboard(request):
    books = Book.objects.all()
    return render(request, "admin_dashboard.html", {"books": books})


# CRUD for Books
@user_passes_test(lambda u: u.is_superuser)
def add_book(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')
    else:
        form = BookForm()
    return render(request, "book_form.html", {"form": form})

@user_passes_test(lambda u: u.is_superuser)
def edit_book(request, pk):
    book = get_object_or_404(Book, id=pk)
    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('admin_dashboard')
    else:
        form = BookForm(instance=book)
    return render(request, "book_form.html", {"form": form})

@user_passes_test(lambda u: u.is_superuser)
def delete_book(request, pk):
    book = get_object_or_404(Book, id=pk)
    book.delete()
    return redirect('admin_dashboard')
