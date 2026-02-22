from django import forms
from .models import Course, Department


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['department', 'code', 'name', 'course_type', 'credits', 'hours_per_week',
                  'semester', 'max_students', 'faculty', 'description', 'is_active']
        widgets = {'description': forms.Textarea(attrs={'rows': 3})}


class DepartmentForm(forms.ModelForm):
    class Meta:
        model = Department
        fields = ['name', 'code', 'description']
        widgets = {'description': forms.Textarea(attrs={'rows': 3})}
