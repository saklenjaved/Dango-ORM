from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Task


# Home view:
# - GET request: show all tasks.
# - POST request: add a new task.
def index(request):
    if request.method == 'POST':
        # Read user input safely and remove extra spaces.
        title = (request.POST.get('title') or '').strip()
        # Save only if title is not empty.
        if title:
            Task.objects.create(title=title)
        # Redirect to prevent duplicate submit on page refresh.
        return redirect('todos:index')

    # For GET requests, load tasks from database.
    tasks = Task.objects.all()
    return render(request, 'todos/index.html', {'tasks': tasks})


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
