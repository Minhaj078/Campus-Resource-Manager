from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import CampusBlock
from .forms import CampusBlockForm


@login_required
def block_list(request):
    query = request.GET.get('q', '')
    block_type = request.GET.get('type', '')
    blocks = CampusBlock.objects.all()
    if query:
        blocks = blocks.filter(Q(name__icontains=query) | Q(code__icontains=query))
    if block_type:
        blocks = blocks.filter(block_type=block_type)
    return render(request, 'blocks/block_list.html', {
        'blocks': blocks, 'query': query, 'block_type': block_type,
        'type_choices': CampusBlock.BLOCK_TYPE_CHOICES,
    })


@login_required
def block_detail(request, pk):
    block = get_object_or_404(CampusBlock, pk=pk)
    classrooms = block.classrooms.all()
    return render(request, 'blocks/block_detail.html', {'block': block, 'classrooms': classrooms})


@login_required
def block_create(request):
    if request.method == 'POST':
        form = CampusBlockForm(request.POST)
        if form.is_valid():
            block = form.save()
            messages.success(request, f'Block "{block.name}" created successfully.')
            return redirect('block_detail', pk=block.pk)
    else:
        form = CampusBlockForm()
    return render(request, 'blocks/block_form.html', {'form': form, 'action': 'Create'})


@login_required
def block_edit(request, pk):
    block = get_object_or_404(CampusBlock, pk=pk)
    if request.method == 'POST':
        form = CampusBlockForm(request.POST, instance=block)
        if form.is_valid():
            form.save()
            messages.success(request, f'Block "{block.name}" updated successfully.')
            return redirect('block_detail', pk=pk)
    else:
        form = CampusBlockForm(instance=block)
    return render(request, 'blocks/block_form.html', {'form': form, 'action': 'Edit', 'block': block})


@login_required
def block_delete(request, pk):
    block = get_object_or_404(CampusBlock, pk=pk)
    if request.method == 'POST':
        name = block.name
        block.delete()
        messages.success(request, f'Block "{name}" deleted.')
        return redirect('block_list')
    return render(request, 'base/confirm_delete.html', {'object': block, 'type': 'Block', 'cancel_url': 'block_list'})
