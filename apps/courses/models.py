from django.db import models


class Department(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['name']

    def __str__(self):
        return f"{self.name} ({self.code})"

    @property
    def total_courses(self):
        return self.courses.count()

    @property
    def total_faculty(self):
        return self.faculty_members.count()

    @property
    def total_students(self):
        return self.students.count()


class Course(models.Model):
    COURSE_TYPE_CHOICES = [
        ('theory', 'Theory'),
        ('lab', 'Laboratory'),
        ('elective', 'Elective'),
        ('project', 'Project'),
        ('seminar', 'Seminar'),
    ]

    SEMESTER_CHOICES = [(str(i), f'Semester {i}') for i in range(1, 9)]

    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name='courses')
    code = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=200)
    course_type = models.CharField(max_length=20, choices=COURSE_TYPE_CHOICES, default='theory')
    credits = models.PositiveIntegerField(default=3)
    hours_per_week = models.PositiveIntegerField(default=3)
    semester = models.CharField(max_length=2, choices=SEMESTER_CHOICES, default='1')
    max_students = models.PositiveIntegerField(default=60)
    description = models.TextField(blank=True)
    syllabus_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    # Faculty assigned
    faculty = models.ForeignKey(
        'faculty.FacultyMember', on_delete=models.SET_NULL,
        null=True, blank=True, related_name='assigned_courses'
    )

    # Students enrolled (ManyToMany)
    enrolled_students = models.ManyToManyField(
        'students.Student', blank=True, related_name='enrolled_courses'
    )

    class Meta:
        ordering = ['department', 'code']

    def __str__(self):
        return f"{self.code} - {self.name}"

    @property
    def enrolled_count(self):
        return self.enrolled_students.count()

    @property
    def enrollment_percentage(self):
        if self.max_students == 0:
            return 0
        return min(round((self.enrolled_count / self.max_students) * 100, 1), 100)

    @property
    def available_seats(self):
        return max(0, self.max_students - self.enrolled_count)

    @property
    def is_full(self):
        return self.enrolled_count >= self.max_students
