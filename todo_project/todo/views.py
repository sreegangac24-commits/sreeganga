from django.shortcuts import render, redirect, get_object_or_404
from .models import Todo
from django.contrib.auth.decorators import login_required

def home(request):
    todos = Todo.objects.all()
    return render(request, 'todo/home.html', {'todos': todos})


@login_required  # <-- add this decorator
def add_todo(request):
    if request.method == 'POST':
        subject = request.POST['subject']
        description = request.POST['description']
        # Assign the currently logged-in user
        Todo.objects.create(
            subject=subject,
            description=description,
            user=request.user
        )
        return redirect('todo:home')  # keep your existing redirect
    return render(request, 'todo/add.html')

def view_todo(request, id):
    todo = get_object_or_404(Todo, id=id)
    return render(request, 'todo/view.html', {'todo': todo})

def edit_todo(request, id):
    todo = get_object_or_404(Todo, id=id)
    if request.method == 'POST':
        todo.subject = request.POST['subject']
        todo.description = request.POST['description']
        todo.save()
        return redirect('/')
    return render(request, 'todo/edit.html', {'todo': todo})

def delete_todo(request, id):
    todo = get_object_or_404(Todo, id=id)
    todo.delete()
    return redirect('/')