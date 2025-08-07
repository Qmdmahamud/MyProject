from django.shortcuts import render,redirect
from django.http import HttpResponse
from tasks.forms import TaskForm,TaskModelForm,TaskDetailModelForm
from tasks.models import Employees,Task,TaskDetail,Project
from datetime import date
from django.db.models import Q,Count,Max,Min,Avg
from django.contrib import messages

# Create your views here.
def home(request):
    return HttpResponse("Welcome to the task management system")
def contact(request):
    return HttpResponse("this is contact page")
def show_task(request):
    return HttpResponse("this is our show_task page")
def manager_dashboard(request):
    type=request.GET.get('type','all')
    # tasks=Task.objects.select_related('details').prefetch_related('assigned_to').all()
    # tasks=Task.objects.select_related('details').prefetch_related('assigned_to').all()
    # total_task=tasks.count()
    # complete_task=Task.objects.filter(status="COMPLETED").count()
    # in_progress_task=Task.objects.filter(status="IN_PROGRESS").count()
    # pending_task=Task.objects.filter(status="PENDING").count()
    counts=Task.objects.aggregate(
        total=Count('id'),
        completed=Count('id',filter=Q(status='COMPLETED')),
        in_progress=Count('id',filter=Q(status='IN_PROGRESS')),
        pending=Count('id',filter=Q(status='PENDING'))
    )
    #Retriving task data
    base_query=Task.objects.select_related('details').prefetch_related('assigned_to')
    if type=='completed':
        tasks=base_query.filter(status='COMPLETED')
    elif type=='in-progress':
        tasks=base_query.filter(status='IN_PROGRESS')
    elif type=='pending':
        tasks=base_query.filter(status='PENDING')
    elif type=='all':
        tasks=base_query.all()
    context={
        "tasks":tasks,
        "counts":counts
    #     "total_task":total_task,
    #     "pending_task":pending_task,
    #     "in_progress_task":in_progress_task,
    #     "complete_task":complete_task
    }
    return render(request,"dashboard/managerdashboard.html",context)
def user_dashboard(request):
    return render(request,"dashboard/user_dashboard.html")
def test(request):
    context ={
        "names":["mahamud","ahmed","john"]
    }
    return render(request,"test.html",context)
def create_task(request):
    # employees= Employees.objects.all()
    # # form =TaskForm(employees={"name":"johon","id":1})
    task_form =TaskModelForm()
    task_detail_form=TaskDetailModelForm()

    if request.method =="POST":
        task_form =TaskModelForm(request.POST)
        task_detail_form=TaskDetailModelForm(request.POST)
        form = TaskModelForm(request.POST)
        if task_form.is_valid() and task_detail_form.is_valid():
            """for django form data"""
            '''for django  form data'''
            # form.save()
            task=task_form.save()
            task_detail=task_detail_form.save(commit=False)
            task_detail.task=task
            task_detail.save()
            # return render(request,'task_form.html',{"form":TaskModelForm(),"message":"task added sucessfully"})
            messages.success(request,"Task Created Successfully")
            return redirect('create-task')
            # print(form.cleaned_data)
            # data =form.cleaned_data
            # title =data.get('title')
            # description=data.get('description')
            # due_date =data.get('due_date')
            # assigned_to =data.get('assigned_to')

            # task= Task.objects.create(title=title,description=description,due_date=due_date)
            # # task.objects.add()
            # for emp_id in assigned_to:
            #     employees = Employees.objects.get(id=emp_id)
            #     task.assigned_to.add(employees)
            # return HttpResponse("Task added successfully")
    context ={"task_form" : task_form,"task_detail_form":task_detail_form}
    return render(request,"task_form.html",context)
def update_task(request,id):
    task=Task.objects.get(id=id)
    # employees= Employees.objects.all()
    # # form =TaskForm(employees={"name":"johon","id":1})
    task_form =TaskModelForm(instance=task)
    if task.details:
        task_detail_form=TaskDetailModelForm(instance=task.details)

    if request.method =="POST":
        task_form =TaskModelForm(request.POST,instance=task)
        task_detail_form=TaskDetailModelForm(request.POST,instance=task.details)
        form = TaskModelForm(request.POST)
        if task_form.is_valid() and task_detail_form.is_valid():
            """for django form data"""
            '''for django  form data'''
            # form.save()
            task=task_form.save()
            task_detail=task_detail_form.save(commit=False)
            task_detail.task=task
            task_detail_form.save()
            # return render(request,'task_form.html',{"form":TaskModelForm(),"message":"task added sucessfully"})
            messages.success(request,"Task Updated Successfully")
            return redirect('update-task',id)
           
    context ={"task_form" : task_form,"task_detail_form":task_detail_form}
    return render(request,"task_form.html",context)

def delete_task(request):
    if request.method=='POST':
        task=Task.objects.get(id=id)
        task.delete()
        messages.success(request,'task deleted successfully')
        return redirect('manager-dashboard')
    else:
        messages.success(request,'task deleted Error')
        return redirect('manager-dashboard')

def view_task(request):
    # tasks = Task.objects.all()
    # task_3=Task.objects.get(pk=1)
    # first_task=Task.objects.first()
    # tasks=Task.objects.filter(status="PENDING")
    # tasks=Task.objects.filter(status="COMPLETED")
    # tasks=Task.objects.filter(due_date=date.today())
    # tasks=Task.objects.exclude(taskdetail__priority="L")
    # tasks=Task.objects.filter(title__icontains="c",status= "PENDING")
    # tasks=Task.objects.filter(Q(status="IN_PROGRESS") | Q(status= "PENDING"))
    # tasks=TaskDetail.objects.select_related('task').all()
    # tasks=Task.objects.select_related('project').all()
    # tasks=Project.objects.prefetch_related('task_set').all()
    # tasks=Task.objects.prefetch_related("assigned_to").all()
    # task_count=Task.objects.aaggregate(num_task=Count('id'))
    task_count=Project.objects.annotate(num_task=Count('task')).order_by('num_task')
    return render(request,"show_task.html",{"tasks":task_count})