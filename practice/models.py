from datetime import date

from django.conf import settings
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Topic(models.Model):
    name = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.name


class Problem(models.Model):
    name = models.CharField(max_length=200, unique=True)
    difficulty = models.CharField(max_length=10, choices=[
        ("easy", "Easy"), ("medium", "Medium"), ("hard", "Hard")])
    topics = models.ManyToManyField(Topic)

    def __str__(self):
        return self.name


class Attempt(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    problem = models.ForeignKey(Problem, on_delete=models.CASCADE)
    day = models.DateField(default=date.today)
    result = models.CharField(max_length=20, choices=[
        ("solved", "Solved"), ("hint", "Hint"), ("not solved", "Not solved")])
    minutes = models.PositiveIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(60)])
    confidence = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)])


class Revision(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    problem = models.ForeignKey(Problem, on_delete=models.CASCADE)
    next_due = models.DateField()

    class Meta:
        constraints = [models.UniqueConstraint(
            fields=["user", "problem"], name="one_revision_per_user_problem")]
    
    def __str__(self):
        return f"{self.problem} - revise on {self.next_due}"
