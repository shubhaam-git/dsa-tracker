from django import forms

from .models import Attempt


class AttemptForm(forms.ModelForm):
    class Meta:
        model = Attempt
        fields = ["problem", "day", "result", "minutes", "confidence"]
        widgets = {"day": forms.DateInput(attrs={"type": "date"})}