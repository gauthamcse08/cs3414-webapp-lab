from django import forms
from .models import StudentTask


class StudentTaskForm(forms.ModelForm):
    class Meta:
        model = StudentTask
        fields = ["title", "subject", "description", "due_date", "status"]
        widgets = {
            "due_date": forms.DateInput(attrs={"type": "date"}),
            "description": forms.Textarea(attrs={"rows": 3}),
        }
