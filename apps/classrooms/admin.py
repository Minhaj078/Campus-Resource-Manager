from django.contrib import admin
from .models import Classroom, ClassroomSchedule
@admin.register(Classroom)
class ClassroomAdmin(admin.ModelAdmin):
    list_display = ['room_number', 'block', 'room_type', 'floor', 'capacity', 'is_available']
    list_filter = ['block', 'room_type', 'is_available']
@admin.register(ClassroomSchedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ['classroom', 'course', 'day_of_week', 'start_time', 'end_time']
