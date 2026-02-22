"""
Seed demo data for Campus Resource Manager.
Run: python manage.py seed_demo_data
"""
from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
import random

User = get_user_model()


class Command(BaseCommand):
    help = 'Seed demo data'

    def handle(self, *args, **kwargs):
        from apps.blocks.models import CampusBlock
        from apps.classrooms.models import Classroom, ClassroomSchedule
        from apps.courses.models import Department, Course
        from apps.faculty.models import FacultyMember
        from apps.students.models import Student
        from datetime import date

        self.stdout.write('🌱 Seeding Campus Resource Manager demo data...')

        if not User.objects.filter(username='admin').exists():
            User.objects.create_superuser('admin', 'admin@campus.edu', 'admin123')
            self.stdout.write('✅ Admin: admin / admin123')

        depts_data = [
            ('Computer Science & Engineering', 'CSE'),
            ('Electronics & Communication', 'ECE'),
            ('Mechanical Engineering', 'ME'),
            ('Civil Engineering', 'CE'),
            ('Business Administration', 'MBA'),
        ]
        depts = {}
        for name, code in depts_data:
            d, _ = Department.objects.get_or_create(code=code, defaults={'name': name})
            depts[code] = d

        blocks_data = [
            ('Academic Block A', 'AB-A', 'academic', 4),
            ('Academic Block B', 'AB-B', 'academic', 3),
            ('Engineering Lab Complex', 'ELC', 'laboratory', 2),
            ('Central Library', 'LIB', 'library', 5),
            ('Administrative Block', 'ADM', 'administrative', 3),
        ]
        blocks = {}
        for name, code, btype, floors in blocks_data:
            b, _ = CampusBlock.objects.get_or_create(code=code, defaults={
                'name': name, 'block_type': btype, 'total_floors': floors,
                'year_built': random.randint(1995, 2020), 'is_active': True
            })
            blocks[code] = b

        room_types = [('lecture', 60), ('lecture', 90), ('lab', 30), ('seminar', 25), ('lecture', 120), ('tutorial', 20)]
        rooms = []
        for b_code, block in blocks.items():
            for i in range(1, random.randint(4, 8)):
                floor = random.randint(1, block.total_floors)
                rt = random.choice(room_types)
                room, created = Classroom.objects.get_or_create(
                    block=block, room_number=f'{floor}0{i}',
                    defaults={
                        'room_type': rt[0], 'capacity': rt[1], 'floor': floor,
                        'has_projector': random.choice([True, False]),
                        'has_ac': random.choice([True, False]),
                        'has_smart_board': random.choice([True, False]),
                        'has_lab_equipment': rt[0] == 'lab',
                        'is_available': True,
                    }
                )
                rooms.append(room)
        self.stdout.write(f'✅ {len(rooms)} classrooms')

        faculty_data = [
            ('Rajesh', 'Kumar', 'CSE', 'professor', 15, 'Machine Learning, AI'),
            ('Priya', 'Sharma', 'CSE', 'associate_professor', 10, 'Data Structures'),
            ('Amit', 'Singh', 'CSE', 'assistant_professor', 5, 'Web Development'),
            ('Neha', 'Gupta', 'ECE', 'professor', 18, 'Signal Processing'),
            ('Suresh', 'Patel', 'ECE', 'associate_professor', 12, 'Embedded Systems'),
            ('Kavita', 'Rao', 'ME', 'professor', 20, 'Thermodynamics'),
            ('Ravi', 'Joshi', 'ME', 'assistant_professor', 4, 'Manufacturing'),
            ('Deepa', 'Nair', 'CE', 'professor', 16, 'Structural Engineering'),
            ('Arun', 'Mehta', 'CE', 'associate_professor', 8, 'Environmental Eng.'),
            ('Sunita', 'Verma', 'MBA', 'professor', 14, 'Finance & Strategy'),
        ]
        faculty_list = []
        for i, (fn, ln, dept, desig, exp, spec) in enumerate(faculty_data):
            f, _ = FacultyMember.objects.get_or_create(
                employee_id=f'FAC{2020+i:04d}',
                defaults={
                    'first_name': fn, 'last_name': ln,
                    'email': f'{fn.lower()}.{ln.lower()}@campus.edu',
                    'department': depts[dept], 'designation': desig,
                    'experience_years': exp, 'specialization': spec,
                    'max_workload_hours': 18, 'status': 'active',
                    'joining_date': date(2020 - exp, 7, 1),
                }
            )
            faculty_list.append(f)
        self.stdout.write(f'✅ {len(faculty_list)} faculty')

        courses_data = [
            ('CSE', 'CS101', 'Programming Fundamentals', 'theory', 4, 4, '1', 70, 0),
            ('CSE', 'CS201', 'Data Structures', 'theory', 4, 4, '3', 65, 1),
            ('CSE', 'CS301', 'Database Management', 'theory', 3, 3, '5', 60, 2),
            ('CSE', 'CS302', 'Web Technologies Lab', 'lab', 2, 4, '5', 30, 2),
            ('CSE', 'CS401', 'Machine Learning', 'theory', 4, 4, '7', 55, 0),
            ('ECE', 'EC101', 'Basic Electronics', 'theory', 4, 4, '1', 70, 3),
            ('ECE', 'EC301', 'Microprocessors Lab', 'lab', 2, 4, '5', 35, 4),
            ('ME', 'ME101', 'Engineering Mechanics', 'theory', 4, 4, '1', 75, 5),
            ('ME', 'ME201', 'Thermodynamics', 'theory', 4, 4, '3', 65, 5),
            ('CE', 'CE101', 'Engineering Drawing', 'lab', 2, 4, '1', 60, 7),
            ('CE', 'CE301', 'Structural Analysis', 'theory', 4, 4, '5', 55, 7),
            ('MBA', 'MBA101', 'Management Principles', 'theory', 3, 3, '1', 50, 9),
            ('MBA', 'MBA201', 'Financial Management', 'theory', 3, 3, '3', 45, 9),
        ]
        course_list = []
        for dept_c, code, name, ctype, credits, hrs, sem, maxst, fidx in courses_data:
            c, _ = Course.objects.get_or_create(code=code, defaults={
                'name': name, 'department': depts[dept_c], 'course_type': ctype,
                'credits': credits, 'hours_per_week': hrs, 'semester': sem,
                'max_students': maxst, 'is_active': True,
                'faculty': faculty_list[fidx] if fidx < len(faculty_list) else None
            })
            course_list.append(c)
        self.stdout.write(f'✅ {len(course_list)} courses')

        first_names = ['Arjun', 'Priya', 'Rahul', 'Ananya', 'Vikram', 'Sneha', 'Kiran', 'Divya', 'Rohan', 'Meera']
        last_names = ['Kumar', 'Sharma', 'Patel', 'Singh', 'Gupta', 'Rao', 'Nair', 'Joshi']
        dept_list = list(depts.values())

        for i in range(1, 101):
            fn = random.choice(first_names)
            ln = random.choice(last_names)
            dept = random.choice(dept_list)
            batch = random.choice([2022, 2023, 2024])
            sem_map = {2022: random.choice([5, 6]), 2023: random.choice([3, 4]), 2024: random.choice([1, 2])}
            s, created = Student.objects.get_or_create(
                student_id=f'2024CS{i:04d}',
                defaults={
                    'first_name': fn, 'last_name': ln,
                    'email': f'{fn.lower()}{i}@student.campus.edu',
                    'department': dept, 'batch_year': batch,
                    'current_semester': sem_map[batch],
                    'status': 'active', 'gender': random.choice(['M', 'F']),
                    'cgpa': round(random.uniform(5.5, 9.8), 2),
                }
            )
            if created:
                dept_courses = [c for c in course_list if c.department == dept and not c.is_full]
                enroll = random.sample(dept_courses, min(3, len(dept_courses)))
                for course in enroll:
                    course.enrolled_students.add(s)

        self.stdout.write('✅ 100 students')

        days = ['MON', 'TUE', 'WED', 'THU', 'FRI']
        times = [('08:00', '10:00'), ('10:00', '12:00'), ('14:00', '16:00'), ('16:00', '18:00')]
        for c in course_list[:8]:
            room = random.choice(rooms[:10])
            ClassroomSchedule.objects.get_or_create(
                classroom=room, course=c, day_of_week=random.choice(days),
                defaults={'start_time': random.choice(times)[0], 'end_time': random.choice(times)[1], 'semester': '2024-ODD'}
            )

        self.stdout.write(self.style.SUCCESS('\n🎉 Done! Login: admin / admin123'))
