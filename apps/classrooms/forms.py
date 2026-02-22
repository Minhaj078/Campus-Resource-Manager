from django import forms
from .models import Classroom, ClassroomSchedule


class ClassroomForm(forms.ModelForm):
    class Meta:
        model = Classroom
        fields = ['block', 'room_number', 'room_type', 'floor', 'capacity',
                  'has_projector', 'has_ac', 'has_smart_board', 'has_lab_equipment',
                  'is_available', 'notes']
        widgets = {'notes': forms.Textarea(attrs={'rows': 2})}


class ClassroomScheduleForm(forms.ModelForm):
    class Meta:
        model = ClassroomSchedule
        fields = ['course', 'day_of_week', 'start_time', 'end_time', 'semester']
        widgets = {
            'start_time': forms.TimeInput(attrs={'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'type': 'time'}),
        }
