from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # path("admin/", admin.site.urls),  # Django admin (optional, you can remove if not needed)
    path("", include("accounts.urls")),
]
