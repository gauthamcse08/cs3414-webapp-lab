from django.shortcuts import get_object_or_404, redirect, render
from .forms import StudentTaskForm
from .models import StudentTask


def task_list(request):
    """Read: list all tasks."""
    status_filter = request.GET.get("status", "")
    tasks = StudentTask.objects.all()
    if status_filter:
        tasks = tasks.filter(status=status_filter)
    return render(
        request,
        "tasks/task_list.html",
        {"tasks": tasks, "status_filter": status_filter},
    )


def task_create(request):
    """Create: add a new task."""
    form = StudentTaskForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect("task_list")
    return render(request, "tasks/task_form.html", {"form": form, "heading": "Add New Task"})


def task_update(request, pk):
    """Update: edit an existing task."""
    task = get_object_or_404(StudentTask, pk=pk)
    form = StudentTaskForm(request.POST or None, instance=task)
    if form.is_valid():
        form.save()
        return redirect("task_list")
    return render(request, "tasks/task_form.html", {"form": form, "heading": "Edit Task"})


def task_delete(request, pk):
    """Delete: confirm and remove a task."""
    task = get_object_or_404(StudentTask, pk=pk)
    if request.method == "POST":
        task.delete()
        return redirect("task_list")
    return render(request, "tasks/task_confirm_delete.html", {"task": task})
