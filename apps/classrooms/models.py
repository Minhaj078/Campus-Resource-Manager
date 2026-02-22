from django.db import models
from apps.blocks.models import CampusBlock


class Classroom(models.Model):
    ROOM_TYPE_CHOICES = [
        ('lecture', 'Lecture Hall'),
        ('lab', 'Laboratory'),
        ('seminar', 'Seminar Room'),
        ('tutorial', 'Tutorial Room'),
        ('auditorium', 'Auditorium'),
        ('conference', 'Conference Room'),
    ]

    block = models.ForeignKey(CampusBlock, on_delete=models.CASCADE, related_name='classrooms')
    room_number = models.CharField(max_length=20)
    room_type = models.CharField(max_length=20, choices=ROOM_TYPE_CHOICES, default='lecture')
    floor = models.PositiveIntegerField(default=1)
    capacity = models.PositiveIntegerField(default=30)
    has_projector = models.BooleanField(default=False)
    has_ac = models.BooleanField(default=False)
    has_smart_board = models.BooleanField(default=False)
    has_lab_equipment = models.BooleanField(default=False)
    is_available = models.BooleanField(default=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('block', 'room_number')
        ordering = ['block', 'floor', 'room_number']

    def __str__(self):
        return f"{self.block.code}-{self.room_number} (Cap: {self.capacity})"

    @property
    def full_name(self):
        return f"{self.block.name} - Room {self.room_number}"

    @property
    def scheduled_courses_count(self):
        return self.schedules.count()

    @property
    def total_enrolled_in_room(self):
        return sum(s.course.enrolled_students.count() for s in self.schedules.all())

    @property
    def utilization_percentage(self):
        if self.capacity == 0:
            return 0
        enrolled = self.total_enrolled_in_room
        return min(round((enrolled / self.capacity) * 100, 1), 100)

    @property
    def amenities_list(self):
        amenities = []
        if self.has_projector: amenities.append('Projector')
        if self.has_ac: amenities.append('AC')
        if self.has_smart_board: amenities.append('Smart Board')
        if self.has_lab_equipment: amenities.append('Lab Equipment')
        return amenities


class ClassroomSchedule(models.Model):
    DAY_CHOICES = [
        ('MON', 'Monday'), ('TUE', 'Tuesday'), ('WED', 'Wednesday'),
        ('THU', 'Thursday'), ('FRI', 'Friday'), ('SAT', 'Saturday'),
    ]

    classroom = models.ForeignKey(Classroom, on_delete=models.CASCADE, related_name='schedules')
    course = models.ForeignKey('courses.Course', on_delete=models.CASCADE, related_name='schedules')
    day_of_week = models.CharField(max_length=3, choices=DAY_CHOICES)
    start_time = models.TimeField()
    end_time = models.TimeField()
    semester = models.CharField(max_length=20, default='2024-ODD')

    class Meta:
        ordering = ['day_of_week', 'start_time']

    def __str__(self):
        return f"{self.course.code} | {self.classroom} | {self.day_of_week} {self.start_time}-{self.end_time}"
