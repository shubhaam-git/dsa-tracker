from datetime import timedelta

from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import redirect, render
from django.utils import timezone

from .forms import AttemptForm
from .models import Problem, Revision


@staff_member_required
def home(request):
    problems = Problem.objects.order_by("name")
    due = Revision.objects.filter(
        user=request.user, next_due__lte=timezone.localdate()
    ).order_by("next_due")
    return render(request, "practice/home.html", {"problems": problems, "due": due})


@staff_member_required
def add_attempt(request):
    form = AttemptForm(request.POST or None)
    if form.is_valid():
        attempt = form.save(commit=False)
        attempt.user = request.user
        attempt.save()
        gaps = {1: 1, 2: 2, 3: 4, 4: 7, 5: 14}
        Revision.objects.update_or_create(
            user=request.user,
            problem=attempt.problem,
            defaults={"next_due": attempt.day + timedelta(days=gaps[attempt.confidence])},
        )
        return redirect("/")
    return render(request, "practice/add.html", {"form": form})