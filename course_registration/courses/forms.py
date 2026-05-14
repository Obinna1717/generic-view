from django import forms
from .models import Student, Course


class StudentRegistrationForm(forms.ModelForm):

    courses = forms.ModelMultipleChoiceField(
        queryset=Course.objects.all(),
        widget=forms.CheckboxSelectMultiple
    )

    class Meta:
        model = Student
        fields = ['student_name', 'matric_number', 'courses']