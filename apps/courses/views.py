from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Course, Department
from .forms import CourseForm, DepartmentForm


@login_required
def course_list(request):
    query = request.GET.get('q', '')
    dept = request.GET.get('dept', '')
    semester = request.GET.get('sem', '')
    courses = Course.objects.select_related('department', 'faculty').filter(is_active=True)
    if query:
        courses = courses.filter(Q(name__icontains=query) | Q(code__icontains=query))
    if dept:
        courses = courses.filter(department__code=dept)
    if semester:
        courses = courses.filter(semester=semester)
    return render(request, 'courses/course_list.html', {
        'courses': courses, 'query': query, 'dept': dept, 'semester': semester,
        'departments': Department.objects.all(),
        'semester_choices': Course.SEMESTER_CHOICES,
    })


@login_required
def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    enrolled = course.enrolled_students.select_related('department').all()
    return render(request, 'courses/course_detail.html', {'course': course, 'enrolled': enrolled})


@login_required
def course_create(request):
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            obj = form.save()
            messages.success(request, f'Course "{obj.name}" created.')
            return redirect('course_detail', pk=obj.pk)
    else:
        form = CourseForm()
    return render(request, 'courses/course_form.html', {'form': form, 'action': 'Create'})


@login_required
def course_edit(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, 'Course updated.')
            return redirect('course_detail', pk=pk)
    else:
        form = CourseForm(instance=course)
    return render(request, 'courses/course_form.html', {'form': form, 'action': 'Edit', 'course': course})


@login_required
def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == 'POST':
        course.delete()
        messages.success(request, 'Course deleted.')
        return redirect('course_list')
    return render(request, 'base/confirm_delete.html', {'object': course, 'type': 'Course', 'cancel_url': 'course_list'})


@login_required
def department_list(request):
    depts = Department.objects.all()
    return render(request, 'courses/department_list.html', {'departments': depts})


@login_required
def department_create(request):
    if request.method == 'POST':
        form = DepartmentForm(request.POST)
        if form.is_valid():
            obj = form.save()
            messages.success(request, f'Department "{obj.name}" created.')
            return redirect('department_list')
    else:
        form = DepartmentForm()
    return render(request, 'courses/department_form.html', {'form': form, 'action': 'Create'})


@login_required
def department_edit(request, pk):
    dept = get_object_or_404(Department, pk=pk)
    if request.method == 'POST':
        form = DepartmentForm(request.POST, instance=dept)
        if form.is_valid():
            form.save()
            messages.success(request, 'Department updated.')
            return redirect('department_list')
    else:
        form = DepartmentForm(instance=dept)
    return render(request, 'courses/department_form.html', {'form': form, 'action': 'Edit', 'dept': dept})


@login_required
def department_delete(request, pk):
    dept = get_object_or_404(Department, pk=pk)
    if request.method == 'POST':
        dept.delete()
        messages.success(request, 'Department deleted.')
        return redirect('department_list')
    return render(request, 'base/confirm_delete.html', {'object': dept, 'type': 'Department', 'cancel_url': 'department_list'})
