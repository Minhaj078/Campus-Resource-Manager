from django import forms
from .models import CampusBlock


class CampusBlockForm(forms.ModelForm):
    class Meta:
        model = CampusBlock
        fields = ['name', 'code', 'block_type', 'total_floors', 'year_built', 'description', 'is_active']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 3}),
        }
