from django.db import models
from apps.courses.models import Department


class FacultyMember(models.Model):
    DESIGNATION_CHOICES = [
        ('professor', 'Professor'),
        ('associate_professor', 'Associate Professor'),
        ('assistant_professor', 'Assistant Professor'),
        ('lecturer', 'Lecturer'),
        ('visiting', 'Visiting Faculty'),
        ('adjunct', 'Adjunct Faculty'),
    ]

    STATUS_CHOICES = [
        ('active', 'Active'),
        ('on_leave', 'On Leave'),
        ('retired', 'Retired'),
        ('resigned', 'Resigned'),
    ]

    employee_id = models.CharField(max_length=20, unique=True)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, related_name='faculty_members')
    designation = models.CharField(max_length=30, choices=DESIGNATION_CHOICES, default='assistant_professor')
    specialization = models.CharField(max_length=200, blank=True)
    qualification = models.CharField(max_length=200, blank=True)
    experience_years = models.PositiveIntegerField(default=0)
    max_workload_hours = models.PositiveIntegerField(default=18, help_text='Max teaching hours per week')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    joining_date = models.DateField(null=True, blank=True)
    photo = models.ImageField(upload_to='faculty/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.get_full_name()} ({self.employee_id})"

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def total_courses(self):
        return self.assigned_courses.filter(is_active=True).count()

    @property
    def current_workload_hours(self):
        return sum(c.hours_per_week for c in self.assigned_courses.filter(is_active=True))

    @property
    def workload_percentage(self):
        if self.max_workload_hours == 0:
            return 0
        return min(round((self.current_workload_hours / self.max_workload_hours) * 100, 1), 100)

    @property
    def workload_status(self):
        pct = self.workload_percentage
        if pct == 0:
            return 'unassigned'
        elif pct < 50:
            return 'underloaded'
        elif pct <= 85:
            return 'optimal'
        elif pct <= 100:
            return 'near_max'
        else:
            return 'overloaded'

    @property
    def total_students(self):
        total = set()
        for course in self.assigned_courses.filter(is_active=True):
            for student in course.enrolled_students.all():
                total.add(student.id)
        return len(total)

    @property
    def remaining_capacity(self):
        return max(0, self.max_workload_hours - self.current_workload_hours)
