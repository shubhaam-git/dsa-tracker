from django import forms

from .models import Attempt


class AttemptForm(forms.ModelForm):
    class Meta:
        model = Attempt
        fields = ["problem", "day", "result", "minutes", "confidence"]
        widgets = {
            "day": forms.DateInput(attrs={"type": "date"}),
            "confidence": forms.Select(
                choices=[("", "Select"), (1, "1"), (2, "2"), (3, "3"), (4, "4"), (5, "5")]
            ),
        }