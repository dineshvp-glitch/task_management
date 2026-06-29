from django import forms

from .models import Sprint


class SprintForm(forms.ModelForm):

    class Meta:

        model = Sprint

        fields = [

            "sprint_name",

            "goal",

            "start_date",

            "end_date",

            "status",

        ]

        widgets = {

            "sprint_name": forms.TextInput(
                attrs={
                    "class": "form-control",
                    "placeholder": "Sprint Name",
                }
            ),

            "goal": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "Sprint Goal",
                }
            ),

            "start_date": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date",
                }
            ),

            "end_date": forms.DateInput(
                attrs={
                    "class": "form-control",
                    "type": "date",
                }
            ),

            "status": forms.Select(
                attrs={
                    "class": "form-select",
                }
            ),

        }