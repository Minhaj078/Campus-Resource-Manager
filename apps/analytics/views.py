from django.shortcuts import render
from django.http import JsonResponse
from django.db.models import Count, Sum, Avg, Q, F
from django.contrib.auth.decorators import login_required

from apps.blocks.models import CampusBlock
from apps.classrooms.models import Classroom, ClassroomSchedule
from apps.courses.models import Course, Department
from apps.faculty.models import FacultyMember
from apps.students.models import Student


@login_required
def dashboard(request):
    """Main dashboard with all KPIs and charts."""
    # ── Core Counts ──────────────────────────────────────────────────────────
    total_blocks = CampusBlock.objects.filter(is_active=True).count()
    total_classrooms = Classroom.objects.count()
    total_courses = Course.objects.filter(is_active=True).count()
    total_faculty = FacultyMember.objects.filter(status='active').count()
    total_students = Student.objects.filter(status='active').count()

    # ── Classroom Utilization ─────────────────────────────────────────────────
    classrooms = Classroom.objects.select_related('block').all()
    total_capacity = sum(c.capacity for c in classrooms)
    total_scheduled = ClassroomSchedule.objects.values('classroom').distinct().count()
    classroom_utilization = round((total_scheduled / max(total_classrooms, 1)) * 100, 1)

    # Top utilized classrooms
    top_classrooms = []
    for c in classrooms:
        top_classrooms.append({
            'name': str(c),
            'block': c.block.name,
            'capacity': c.capacity,
            'enrolled': c.total_enrolled_in_room,
            'utilization': c.utilization_percentage,
        })
    top_classrooms = sorted(top_classrooms, key=lambda x: x['utilization'], reverse=True)[:10]

    # ── Block Utilization ────────────────────────────────────────────────────
    blocks = CampusBlock.objects.filter(is_active=True)
    block_data = []
    for b in blocks:
        block_data.append({
            'name': b.name,
            'code': b.code,
            'classrooms': b.total_classrooms,
            'capacity': b.total_capacity,
            'utilization': b.utilization_rate,
            'type': b.block_type,
        })

    # ── Faculty Workload ─────────────────────────────────────────────────────
    faculty_all = FacultyMember.objects.filter(status='active').select_related('department')
    workload_data = {
        'unassigned': 0, 'underloaded': 0, 'optimal': 0, 'near_max': 0, 'overloaded': 0
    }
    faculty_workload_list = []
    for f in faculty_all:
        status = f.workload_status
        workload_data[status] = workload_data.get(status, 0) + 1
        faculty_workload_list.append({
            'name': f.get_full_name(),
            'id': f.id,
            'department': f.department.name if f.department else 'N/A',
            'designation': f.get_designation_display(),
            'courses': f.total_courses,
            'hours': f.current_workload_hours,
            'max_hours': f.max_workload_hours,
            'percentage': f.workload_percentage,
            'status': status,
        })
    faculty_workload_list.sort(key=lambda x: x['percentage'], reverse=True)

    # ── Department Stats ──────────────────────────────────────────────────────
    departments = Department.objects.annotate(
        num_courses=Count('courses', filter=Q(courses__is_active=True)),
        num_faculty=Count('faculty_members', filter=Q(faculty_members__status='active')),
        num_students=Count('students', filter=Q(students__status='active')),
    )

    dept_data = [{
        'name': d.name,
        'code': d.code,
        'courses': d.num_courses,
        'faculty': d.num_faculty,
        'students': d.num_students,
    } for d in departments]

    # ── Course Enrollment ────────────────────────────────────────────────────
    courses_data = Course.objects.filter(is_active=True).select_related('department', 'faculty')
    enrollment_overview = []
    for c in courses_data:
        enrollment_overview.append({
            'code': c.code,
            'name': c.name,
            'department': c.department.code,
            'enrolled': c.enrolled_count,
            'max': c.max_students,
            'percentage': c.enrollment_percentage,
            'is_full': c.is_full,
        })
    enrollment_overview.sort(key=lambda x: x['percentage'], reverse=True)

    # ── Recent Activity ───────────────────────────────────────────────────────
    recent_students = Student.objects.order_by('-created_at')[:5]
    recent_faculty = FacultyMember.objects.order_by('-created_at')[:5]
    recent_courses = Course.objects.order_by('-created_at')[:5]

    # ── Summary Insights ─────────────────────────────────────────────────────
    avg_enrollment = sum(e['percentage'] for e in enrollment_overview) / max(len(enrollment_overview), 1)
    overloaded_faculty = workload_data.get('overloaded', 0)
    full_courses = sum(1 for c in enrollment_overview if c['is_full'])

    context = {
        'total_blocks': total_blocks,
        'total_classrooms': total_classrooms,
        'total_courses': total_courses,
        'total_faculty': total_faculty,
        'total_students': total_students,
        'total_capacity': total_capacity,
        'classroom_utilization': classroom_utilization,
        'top_classrooms': top_classrooms[:8],
        'block_data': block_data,
        'workload_data': workload_data,
        'faculty_workload_list': faculty_workload_list[:15],
        'dept_data': dept_data,
        'enrollment_overview': enrollment_overview[:15],
        'recent_students': recent_students,
        'recent_faculty': recent_faculty,
        'recent_courses': recent_courses,
        'avg_enrollment': round(avg_enrollment, 1),
        'overloaded_faculty': overloaded_faculty,
        'full_courses': full_courses,
    }
    return render(request, 'analytics/dashboard.html', context)


@login_required
def capacity_analysis(request):
    """Detailed capacity utilization analysis."""
    blocks = CampusBlock.objects.filter(is_active=True).prefetch_related('classrooms')
    classrooms = Classroom.objects.select_related('block').all()

    # Classroom type distribution
    type_data = {}
    for c in classrooms:
        t = c.get_room_type_display()
        if t not in type_data:
            type_data[t] = {'count': 0, 'capacity': 0}
        type_data[t]['count'] += 1
        type_data[t]['capacity'] += c.capacity

    context = {
        'blocks': blocks,
        'classrooms': classrooms,
        'type_data': type_data,
    }
    return render(request, 'analytics/capacity_analysis.html', context)


@login_required
def workload_analysis(request):
    """Detailed faculty workload analysis."""
    faculty = FacultyMember.objects.filter(status='active').select_related('department').prefetch_related('assigned_courses')
    departments = Department.objects.all()

    dept_filter = request.GET.get('dept')
    if dept_filter:
        faculty = faculty.filter(department__code=dept_filter)

    context = {
        'faculty': faculty,
        'departments': departments,
        'dept_filter': dept_filter,
    }
    return render(request, 'analytics/workload_analysis.html', context)


# ── JSON API endpoints ──────────────────────────────────────────────────────

@login_required
def api_block_utilization(request):
    blocks = CampusBlock.objects.filter(is_active=True)
    data = {
        'labels': [b.name for b in blocks],
        'utilization': [b.utilization_rate for b in blocks],
        'capacity': [b.total_capacity for b in blocks],
    }
    return JsonResponse(data)


@login_required
def api_faculty_workload(request):
    faculty = FacultyMember.objects.filter(status='active')
    data = {
        'labels': [f.get_full_name() for f in faculty],
        'hours': [f.current_workload_hours for f in faculty],
        'max_hours': [f.max_workload_hours for f in faculty],
        'percentage': [f.workload_percentage for f in faculty],
    }
    return JsonResponse(data)


@login_required
def api_enrollment_stats(request):
    courses = Course.objects.filter(is_active=True)
    data = {
        'labels': [c.code for c in courses],
        'enrolled': [c.enrolled_count for c in courses],
        'max': [c.max_students for c in courses],
    }
    return JsonResponse(data)


@login_required
def api_department_stats(request):
    depts = Department.objects.annotate(
        num_students=Count('students'),
        num_faculty=Count('faculty_members'),
        num_courses=Count('courses'),
    )
    data = {
        'labels': [d.name for d in depts],
        'students': [d.num_students for d in depts],
        'faculty': [d.num_faculty for d in depts],
        'courses': [d.num_courses for d in depts],
    }
    return JsonResponse(data)
