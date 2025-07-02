from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def home(request):
    return HttpResponse("Welcome to the task management system")
def contact(request):
    return HttpResponse("this is contact page")
def show_task(request):
    return HttpResponse("this is our show_task page")
def manager_dashboard(request):
    return render(request,"dashboard/managerdashboard.html")
def user_dashboard(request):
    return render(request,"dashboard/user_dashboard.html")
def test(request):
    context ={
        "names":["mahamud","ahmed","john"]
    }
    return render(request,"test.html",context)