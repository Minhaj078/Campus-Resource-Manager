from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Student
from .forms import StudentForm
from apps.courses.models import Department, Course


@login_required
def student_list(request):
    query = request.GET.get('q', '')
    dept = request.GET.get('dept', '')
    batch = request.GET.get('batch', '')
    semester = request.GET.get('sem', '')
    students = Student.objects.select_related('department').filter(status='active')
    if query:
        students = students.filter(Q(first_name__icontains=query) | Q(last_name__icontains=query) | Q(student_id__icontains=query))
    if dept:
        students = students.filter(department__code=dept)
    if batch:
        students = students.filter(batch_year=batch)
    if semester:
        students = students.filter(current_semester=semester)
    batches = Student.objects.values_list('batch_year', flat=True).distinct().order_by('-batch_year')
    return render(request, 'students/student_list.html', {
        'students': students, 'query': query, 'dept': dept, 'batch': batch, 'semester': semester,
        'departments': Department.objects.all(), 'batches': batches,
    })


@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    enrolled = student.enrolled_courses.select_related('department', 'faculty').all()
    available_courses = Course.objects.filter(is_active=True).exclude(enrolled_students=student)
    return render(request, 'students/student_detail.html', {
        'student': student, 'enrolled': enrolled, 'available_courses': available_courses
    })


@login_required
def student_create(request):
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save()
            messages.success(request, f'Student {obj.get_full_name()} created.')
            return redirect('student_detail', pk=obj.pk)
    else:
        form = StudentForm()
    return render(request, 'students/student_form.html', {'form': form, 'action': 'Create'})


@login_required
def student_edit(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, request.FILES, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated.')
            return redirect('student_detail', pk=pk)
    else:
        form = StudentForm(instance=student)
    return render(request, 'students/student_form.html', {'form': form, 'action': 'Edit', 'student': student})


@login_required
def student_delete(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted.')
        return redirect('student_list')
    return render(request, 'base/confirm_delete.html', {'object': student, 'type': 'Student', 'cancel_url': 'student_list'})


@login_required
def enroll_course(request, student_pk):
    student = get_object_or_404(Student, pk=student_pk)
    if request.method == 'POST':
        course_id = request.POST.get('course_id')
        if course_id:
            try:
                course = Course.objects.get(pk=course_id, is_active=True)
                if not course.is_full:
                    course.enrolled_students.add(student)
                    messages.success(request, f'Enrolled in {course.name}.')
                else:
                    messages.error(request, f'Course {course.name} is full.')
            except Course.DoesNotExist:
                messages.error(request, 'Course not found.')
    return redirect('student_detail', pk=student_pk)


@login_required
def unenroll_course(request, student_pk, course_pk):
    student = get_object_or_404(Student, pk=student_pk)
    course = get_object_or_404(Course, pk=course_pk)
    if request.method == 'POST':
        course.enrolled_students.remove(student)
        messages.success(request, f'Unenrolled from {course.name}.')
    return redirect('student_detail', pk=student_pk)
