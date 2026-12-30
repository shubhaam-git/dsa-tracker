from django.contrib import admin
from django.urls import path

from practice import views

urlpatterns = [
    path("", views.home),
    path("add/", views.add_attempt),
    path("admin/", admin.site.urls),
]