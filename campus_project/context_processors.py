def global_stats(request):
    """Inject global counts into all templates."""
    try:
        from apps.blocks.models import CampusBlock
        from apps.classrooms.models import Classroom
        from apps.courses.models import Course
        from apps.faculty.models import FacultyMember
        from apps.students.models import Student
        return {
            'g_blocks': CampusBlock.objects.count(),
            'g_classrooms': Classroom.objects.count(),
            'g_courses': Course.objects.count(),
            'g_faculty': FacultyMember.objects.count(),
            'g_students': Student.objects.count(),
        }
    except Exception:
        return {}
