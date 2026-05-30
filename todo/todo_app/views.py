from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from .models import todo

@require_http_methods(["GET", "POST"])
def signup(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html', {'error': 'Username already exists'})
        
        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)
        return redirect('todo')
    
    return render(request, 'signup.html')

@require_http_methods(["GET", "POST"])
def user_login(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('todo')
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    
    return render(request, 'login.html')

@require_http_methods(["GET"])
def user_logout(request):
    logout(request)
    return redirect('login')

@login_required(login_url='login')
@require_http_methods(["GET", "POST"])
def todo_view(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        if title:
            todo.objects.create(title=title, user=request.user)
        return redirect('todo')
    
    todos = todo.objects.filter(user=request.user).order_by('-date')
    return render(request, 'todo.html', {'todos': todos})

@login_required(login_url='login')
@require_http_methods(["POST"])
def delete_todo(request, srno):
    todo_item = get_object_or_404(todo, srno=srno, user=request.user)
    todo_item.delete()
    return redirect('todo')
