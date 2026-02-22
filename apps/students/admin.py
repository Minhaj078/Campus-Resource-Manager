from django.contrib import admin
from .models import Student
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['get_full_name', 'student_id', 'department', 'current_semester', 'batch_year', 'status']
    list_filter = ['department', 'current_semester', 'batch_year', 'status']
    search_fields = ['first_name', 'last_name', 'student_id']
