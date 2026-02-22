from django.contrib import admin
from .models import Department, Course
@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ['name', 'code']
@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['code', 'name', 'department', 'credits', 'semester', 'is_active']
    list_filter = ['department', 'semester', 'is_active', 'course_type']
    filter_horizontal = ['enrolled_students']
