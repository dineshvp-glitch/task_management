from django import forms

from accounts.models import CustomUser
from .models import Project


class ProjectForm(forms.ModelForm):

    team_members = forms.ModelMultipleChoiceField(
        queryset=CustomUser.objects.all(),
        required=False,
        widget=forms.SelectMultiple(
            attrs={
                "class": "form-select",
                "size": "8",
            }
        ),
    )

    class Meta:
        model = Project

        fields = [
            "project_name",
            "description",
            "start_date",
            "end_date",
            "status",
            "team_members",
        ]

        widgets = {
            "project_name": forms.TextInput(attrs={
                "class": "form-control"
            }),

            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4
            }),

            "start_date": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),

            "end_date": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),

            "status": forms.Select(attrs={
                "class": "form-select"
            }),
        }