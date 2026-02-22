from django import forms
from .models import FacultyMember


class FacultyForm(forms.ModelForm):
    class Meta:
        model = FacultyMember
        fields = ['employee_id', 'first_name', 'last_name', 'email', 'phone',
                  'department', 'designation', 'specialization', 'qualification',
                  'experience_years', 'max_workload_hours', 'status', 'joining_date', 'photo']
        widgets = {
            'joining_date': forms.DateInput(attrs={'type': 'date'}),
            'specialization': forms.TextInput(),
            'qualification': forms.TextInput(),
        }
