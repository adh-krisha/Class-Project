from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import User

def home(request):
    return render(request, 'myapp/home.html')

def about(request):
    return HttpResponse("About Page")


def register(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")
        conformPassword = request.POST.get("conformPassword")

        
        if password != conformPassword:
            return render(request, 'myapp/register.html', {'error':'Confirm password doesnot match!'})

        if User.objects.filter(username= username).exists():
            return render(request, 'myapp/register.html', {'error':'User with this username already exists'})
        
        User.objects.create(
            username = username,
            email = email,
            password = password
        )
        return redirect('login')
        

        



    return render(request, 'myapp/register.html')

def login(request):
    if request.method=="POST":
        username= request.POST.get("username")
        password=request.POST.get("password")
        username=User.objects.filter(username=username,password=password).first()
        if user:
            return redirect('dashboard')
        else:
                return render(request,'myapp/login.html',{'error':{'invalid credentials!!'}})

    return render(request, 'myapp/login.html')


def dashboard(request):
    if not request.session.get('user_id'):
        return redirect('login')
    return render(request, 'myapp/dashboard.html')   


