from django.contrib import admin
from .models import FacultyMember
@admin.register(FacultyMember)
class FacultyAdmin(admin.ModelAdmin):
    list_display = ['get_full_name', 'employee_id', 'department', 'designation', 'status']
    list_filter = ['department', 'designation', 'status']
    search_fields = ['first_name', 'last_name', 'employee_id']
