from .models import Todo
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import HttpRequest
from django.shortcuts import redirect, render 


def home(request):
    return render(request,'home.html')

def signup(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        password = request.POST.get('passwd')
        user = User.objects.create_user(name,email,password)
        user.save()
        redirect('/login')
    return render(request, 'signup.html')

def login1(request):
    if request.method=='POST':
        name = request.POST.get('name')
        password = request.POST.get('passwd')
        user = authenticate(request, username=name, password=password)
        if user:
            login(request,user)
            return redirect('/todo')  
        return render(request,'login.html',{'msg':'fail'})
    return render(request,'login.html',{'msg':'pass'})

@login_required(login_url='/login')
def signout(request):
    logout(request)
    return redirect('/login')

@login_required(login_url='/login')
def todo(request):
    if request.method=='POST':
        title = request.POST.get('title')
        user = request.user

        item = Todo(title=title,user=user)
        item.save()
    result = Todo.objects.filter(user=request.user).order_by('date')
    return render(request,'todo.html',{'res':result})

@login_required(login_url='/login')
def edit_todo(request:HttpRequest,slno:int):
    if request.method=='POST':
        new_title = request.POST.get('title')
        print(new_title)
        obj = Todo.objects.get(slno=slno)
        obj.title = new_title
        obj.save()
        user = request.user
        result = Todo.objects.filter(user=user).order_by('date')
        return redirect('/todo',{'res':result})
    result = Todo.objects.filter(user=request.user).order_by('date')
    return render(request,'edit_todo.html',{'res':result})

@login_required(login_url='/login')
def delete_todo(request:HttpRequest, slno:int):
    task = Todo.objects.get(slno=slno)
    task.delete()
    result = Todo.objects.filter(user=request.user).order_by('date')
    return redirect('/todo',{'res':result})

def toggle_theme(request):
    current = request.COOKIES.get('theme', 'light')
    new = 'dark' if current == 'light' else 'light'
    response = redirect(request.META.get('HTTP_REFERER', '/'))
    response.set_cookie('theme', new, max_age=365*24*60*60)  # 1 year
    return response