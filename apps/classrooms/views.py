from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Classroom, ClassroomSchedule
from .forms import ClassroomForm, ClassroomScheduleForm
from apps.blocks.models import CampusBlock


@login_required
def classroom_list(request):
    query = request.GET.get('q', '')
    block_id = request.GET.get('block', '')
    room_type = request.GET.get('type', '')
    classrooms = Classroom.objects.select_related('block').all()
    if query:
        classrooms = classrooms.filter(Q(room_number__icontains=query) | Q(block__name__icontains=query))
    if block_id:
        classrooms = classrooms.filter(block_id=block_id)
    if room_type:
        classrooms = classrooms.filter(room_type=room_type)
    return render(request, 'classrooms/classroom_list.html', {
        'classrooms': classrooms, 'query': query, 'block_id': block_id, 'room_type': room_type,
        'blocks': CampusBlock.objects.all(),
        'type_choices': Classroom.ROOM_TYPE_CHOICES,
    })


@login_required
def classroom_detail(request, pk):
    classroom = get_object_or_404(Classroom, pk=pk)
    schedules = classroom.schedules.select_related('course').all()
    return render(request, 'classrooms/classroom_detail.html', {'classroom': classroom, 'schedules': schedules})


@login_required
def classroom_create(request):
    if request.method == 'POST':
        form = ClassroomForm(request.POST)
        if form.is_valid():
            obj = form.save()
            messages.success(request, f'Classroom {obj} created.')
            return redirect('classroom_detail', pk=obj.pk)
    else:
        form = ClassroomForm()
    return render(request, 'classrooms/classroom_form.html', {'form': form, 'action': 'Create'})


@login_required
def classroom_edit(request, pk):
    classroom = get_object_or_404(Classroom, pk=pk)
    if request.method == 'POST':
        form = ClassroomForm(request.POST, instance=classroom)
        if form.is_valid():
            form.save()
            messages.success(request, 'Classroom updated.')
            return redirect('classroom_detail', pk=pk)
    else:
        form = ClassroomForm(instance=classroom)
    return render(request, 'classrooms/classroom_form.html', {'form': form, 'action': 'Edit', 'classroom': classroom})


@login_required
def classroom_delete(request, pk):
    classroom = get_object_or_404(Classroom, pk=pk)
    if request.method == 'POST':
        classroom.delete()
        messages.success(request, 'Classroom deleted.')
        return redirect('classroom_list')
    return render(request, 'base/confirm_delete.html', {'object': classroom, 'type': 'Classroom', 'cancel_url': 'classroom_list'})


@login_required
def schedule_add(request, classroom_pk):
    classroom = get_object_or_404(Classroom, pk=classroom_pk)
    if request.method == 'POST':
        form = ClassroomScheduleForm(request.POST)
        if form.is_valid():
            schedule = form.save(commit=False)
            schedule.classroom = classroom
            schedule.save()
            messages.success(request, 'Schedule added.')
            return redirect('classroom_detail', pk=classroom_pk)
    else:
        form = ClassroomScheduleForm()
    return render(request, 'classrooms/schedule_form.html', {'form': form, 'classroom': classroom})


@login_required
def schedule_delete(request, pk):
    schedule = get_object_or_404(ClassroomSchedule, pk=pk)
    classroom_pk = schedule.classroom.pk
    if request.method == 'POST':
        schedule.delete()
        messages.success(request, 'Schedule removed.')
    return redirect('classroom_detail', pk=classroom_pk)
