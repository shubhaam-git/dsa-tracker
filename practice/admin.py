from django.contrib import admin

from .models import Attempt, Problem, Revision, Topic

admin.site.register(Topic)
admin.site.register(Problem)
admin.site.register(Attempt)
admin.site.register(Revision)