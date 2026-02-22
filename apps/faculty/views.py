from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import FacultyMember
from .forms import FacultyForm
from apps.courses.models import Department


@login_required
def faculty_list(request):
    query = request.GET.get('q', '')
    dept = request.GET.get('dept', '')
    designation = request.GET.get('desig', '')
    faculty = FacultyMember.objects.select_related('department').all()
    if query:
        faculty = faculty.filter(Q(first_name__icontains=query) | Q(last_name__icontains=query) | Q(employee_id__icontains=query))
    if dept:
        faculty = faculty.filter(department__code=dept)
    if designation:
        faculty = faculty.filter(designation=designation)
    return render(request, 'faculty/faculty_list.html', {
        'faculty': faculty, 'query': query, 'dept': dept, 'designation': designation,
        'departments': Department.objects.all(),
        'designation_choices': FacultyMember.DESIGNATION_CHOICES,
    })


@login_required
def faculty_detail(request, pk):
    member = get_object_or_404(FacultyMember, pk=pk)
    courses = member.assigned_courses.filter(is_active=True)
    return render(request, 'faculty/faculty_detail.html', {'member': member, 'courses': courses})


@login_required
def faculty_create(request):
    if request.method == 'POST':
        form = FacultyForm(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save()
            messages.success(request, f'Faculty member {obj.get_full_name()} created.')
            return redirect('faculty_detail', pk=obj.pk)
    else:
        form = FacultyForm()
    return render(request, 'faculty/faculty_form.html', {'form': form, 'action': 'Create'})


@login_required
def faculty_edit(request, pk):
    member = get_object_or_404(FacultyMember, pk=pk)
    if request.method == 'POST':
        form = FacultyForm(request.POST, request.FILES, instance=member)
        if form.is_valid():
            form.save()
            messages.success(request, 'Faculty member updated.')
            return redirect('faculty_detail', pk=pk)
    else:
        form = FacultyForm(instance=member)
    return render(request, 'faculty/faculty_form.html', {'form': form, 'action': 'Edit', 'member': member})


@login_required
def faculty_delete(request, pk):
    member = get_object_or_404(FacultyMember, pk=pk)
    if request.method == 'POST':
        member.delete()
        messages.success(request, 'Faculty member deleted.')
        return redirect('faculty_list')
    return render(request, 'base/confirm_delete.html', {'object': member, 'type': 'Faculty Member', 'cancel_url': 'faculty_list'})
