from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from .models import Task

class TaskListView(ListView):
    model = Task
    template_name = 'todo/task_list.html'
    context_object_name = 'tasks'

class TaskCreateView(CreateView):
    model = Task
    fields = ['title', 'completed']
    success_url = reverse_lazy('task_list')
    template_name = 'todo/task_form.html'

class TaskUpdateView(UpdateView):
    model = Task
    fields = ['title', 'completed']
    success_url = reverse_lazy('task_list')
    template_name = 'todo/task_form.html'

class TaskDeleteView(DeleteView):
    model = Task
    context_object_name = 'task'
    success_url = reverse_lazy('task_list')
    template_name = 'todo/task_confirm_delete.html'
