from django import forms
from .models import Student


class StudentForm(forms.ModelForm):

    class Meta:
        model = Student
        fields = ['name', 'email', 'phone', 'course', 'age']

    def clean_name(self):
        name = self.cleaned_data['name'].strip()
        if len(name) < 2:
            raise forms.ValidationError(
                "Name must contain at least 2 characters."
            )
        return name

    def clean_age(self):
        age = self.cleaned_data['age']
        if age < 1 or age > 100:
            raise forms.ValidationError(
                "Enter an age between 1 and 100."
            )
        return age
