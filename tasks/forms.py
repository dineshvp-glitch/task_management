from django import forms

from .models import Task, Comment, Attachment


class TaskForm(forms.ModelForm):

    class Meta:
        model = Task

        fields = [
            "project",
            "title",
            "description",
            "priority",
            "status",
            "assignee",
            "dependency",
            "start_date",
            "due_date",
            "estimated_time",
        ]

        widgets = {

            "project": forms.Select(attrs={
                "class": "form-select"
            }),

            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Task Title"
            }),

            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4
            }),

            "priority": forms.Select(attrs={
                "class": "form-select"
            }),

            "status": forms.Select(attrs={
                "class": "form-select"
            }),

            "assignee": forms.Select(attrs={
                "class": "form-select"
            }),

            "dependency": forms.Select(attrs={
                "class": "form-select"
            }),

            "start_date": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),

            "due_date": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),

            "estimated_time": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Estimated Hours"
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # Exclude the current task from its own dependency list
        if self.instance and self.instance.pk:
            self.fields["dependency"].queryset = Task.objects.exclude(
                pk=self.instance.pk
            )
        else:
            self.fields["dependency"].queryset = Task.objects.all()

    def clean(self):
        cleaned_data = super().clean()

        dependency = cleaned_data.get("dependency")
        status = cleaned_data.get("status")

        # Prevent moving a task to In Progress if its dependency isn't completed
        if (
            dependency
            and status == "IN_PROGRESS"
            and dependency.status != "DONE"
        ):
            raise forms.ValidationError(
                f'The dependency "{dependency.title}" must be completed before this task can be moved to In Progress.'
            )

        return cleaned_data
class CommentForm(forms.ModelForm):

    class Meta:

        model = Comment

        fields = [

            "comment",

        ]

        widgets = {

            "comment": forms.Textarea(

                attrs={

                    "class": "form-control",

                    "rows": 3,

                    "placeholder": "Write your comment here..."

                }

            )

        }
class AttachmentForm(forms.ModelForm):

    class Meta:

        model = Attachment

        fields = [

            "file",

        ]

        widgets = {

            "file": forms.ClearableFileInput(

                attrs={

                    "class": "form-control"

                }

            )

        }