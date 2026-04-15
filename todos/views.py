from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Category, Task


# Home view:
# - GET request: show all tasks.
# - POST request: add category or add task.
def index(request):
    valid_priorities = {code for code, _ in Task.PRIORITY_CHOICES}

    if request.method == 'POST':
        # Handle category form first.
        category_name = (request.POST.get('category_name') or '').strip()
        if category_name:
            # Create category only if not already present.
            Category.objects.get_or_create(name=category_name[:100])
            return redirect('todos:index')

        # Handle task form.
        title = (request.POST.get('title') or '').strip()
        category_id = (request.POST.get('category_id') or '').strip()
        priority = (request.POST.get('priority') or Task.PRIORITY_MEDIUM).strip().upper()
        if title:
            selected_category = None
            if category_id.isdigit():
                selected_category = Category.objects.filter(pk=int(category_id)).first()
            if priority not in valid_priorities:
                priority = Task.PRIORITY_MEDIUM
            Task.objects.create(
                title=title[:200],
                category=selected_category,
                priority=priority,
            )
        # Redirect to prevent duplicate submit on page refresh.
        return redirect('todos:index')

    # For GET requests, load tasks from database.
    tasks = Task.objects.select_related('category').all()
    categories = Category.objects.all()
    return render(
        request,
        'todos/index.html',
        {
            'tasks': tasks,
            'categories': categories,
            'priority_choices': Task.PRIORITY_CHOICES,
        },
    )


# Toggle task completion status.
@require_POST
def toggle(request, pk):
    # Find task by id or return 404 page.
    task = get_object_or_404(Task, pk=pk)
    # Reverse done value: True->False or False->True.
    task.done = not task.done
    # Save only done field.
    task.save(update_fields=['done'])
    return redirect('todos:index')


# Delete one task from database.
@require_POST
def delete_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('todos:index')


# Edit one task:
# - GET: show current data in form
# - POST: save updated task title/category
def edit_task(request, pk):
    task = get_object_or_404(Task, pk=pk)
    valid_priorities = {code for code, _ in Task.PRIORITY_CHOICES}

    if request.method == 'POST':
        # Read and clean submitted values.
        title = (request.POST.get('title') or '').strip()
        category_id = (request.POST.get('category_id') or '').strip()
        priority = (request.POST.get('priority') or Task.PRIORITY_MEDIUM).strip().upper()

        # Save only if title is not empty.
        if title:
            task.title = title[:200]
            task.category = None
            if category_id.isdigit():
                task.category = Category.objects.filter(pk=int(category_id)).first()
            if priority in valid_priorities:
                task.priority = priority
            else:
                task.priority = Task.PRIORITY_MEDIUM
            task.save(update_fields=['title', 'category', 'priority'])
            return redirect('todos:index')

    # Load categories for dropdown in edit form.
    categories = Category.objects.all()
    return render(
        request,
        'todos/edit_task.html',
        {
            'task': task,
            'categories': categories,
            'priority_choices': Task.PRIORITY_CHOICES,
        },
    )
