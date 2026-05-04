from django import forms
from .models import Reminder



class TodoForm(forms.ModelForm ):
    class Meta:
        model=Reminder
        # fields="__all__"
        exclude=["status"]
        widgets={
            'title':forms.TextInput(attrs={'class':"form-control"}),
            'description':forms.Textarea(attrs={'class':"form-control"}),
            'date':forms.DateInput(attrs={'class':"form-control"}),
        }