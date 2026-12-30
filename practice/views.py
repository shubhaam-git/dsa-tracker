from django.shortcuts import render

from .models import Problem


def home(request):
    problems = Problem.objects.order_by("name")
    return render(request, "practice/home.html", {"problems": problems})