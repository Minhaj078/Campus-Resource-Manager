from django.db import models


class CampusBlock(models.Model):
    BLOCK_TYPE_CHOICES = [
        ('academic', 'Academic'),
        ('administrative', 'Administrative'),
        ('laboratory', 'Laboratory'),
        ('library', 'Library'),
        ('hostel', 'Hostel'),
        ('sports', 'Sports'),
        ('medical', 'Medical'),
    ]

    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, unique=True)
    block_type = models.CharField(max_length=20, choices=BLOCK_TYPE_CHOICES, default='academic')
    total_floors = models.PositiveIntegerField(default=1)
    year_built = models.PositiveIntegerField(null=True, blank=True)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.code})"

    @property
    def total_classrooms(self):
        return self.classrooms.count()

    @property
    def total_capacity(self):
        return sum(c.capacity for c in self.classrooms.all())

    @property
    def total_enrolled(self):
        total = 0
        for classroom in self.classrooms.all():
            for schedule in classroom.schedules.all():
                total += schedule.course.enrolled_students.count()
        return total

    @property
    def utilization_rate(self):
        cap = self.total_capacity
        if cap == 0:
            return 0
        # Utilization based on active schedules occupying rooms
        scheduled_rooms = self.classrooms.filter(schedules__isnull=False).distinct().count()
        total_rooms = self.total_classrooms
        if total_rooms == 0:
            return 0
        return round((scheduled_rooms / total_rooms) * 100, 1)

    @property
    def available_classrooms(self):
        return self.classrooms.filter(is_available=True).count()
