from django.shortcuts import render,redirect
from django.http import HttpResponse
from django.views import View
from tasks.forms import TaskForm,TaskModelForm,TaskDetailModelForm
from tasks.models import Task,TaskDetail,Project
from datetime import date
from django.db.models import Q,Count,Max,Min,Avg
from django.utils.decorators import method_decorator
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.views.generic import TemplateView,ListView,DeleteView,DetailView,UpdateView
from django.views.generic.base import ContextMixin
# from .forms import crea
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin,UserPassesTestMixin
from django.contrib.auth.decorators import user_passes_test,login_required,permission_required
from django.urls import reverse_lazy
from django.views.generic.base import RedirectView


#veriablr
decorators=[login_required,permission_required("tasks.add_task",login_url='no-permission')]
#classbased reuse example
class Gretings(View):
    gretings='Hellow Everyone'
    def get(self,request):
        return HttpResponse(self.gretings)
class HiGreatings(Gretings):
    gretings='Hi everyone , all are ok?'

# Create your views here.
def home(request):
    return HttpResponse("Welcome to the task management system")
def contact(request):
    return HttpResponse("this is contact page")
def show_task(request):
    return HttpResponse("this is our show_task page")


def is_manager(user):
    return user.groups.filter(name='Manager').exists()

def is_employee(user):
    return user.groups.filter(name='Manager').exists()
def is_admin(user):
    return user.groups.filter(name='Manager').exists()


@user_passes_test(is_manager,login_url='no-permission')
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
def is_user(user):
    return user.groups.filter(name='User').exists()
@user_passes_test(is_user,login_url='no-permission')
def user_dashboard(request):
    return render(request,"dashboard/user_dashboard.html")
def test(request):
    context ={
        "names":["mahamud","ahmed","john"]
    }
    return render(request,"test.html",context)


# @login_required
# @permission_required("tasks.add_task", login_url='no-permission')
# def create_task(request):
#     if request.method == "POST":
#         # POST + FILES উভয়ই ফর্মে পাঠানো
#         task_form = TaskModelForm(request.POST)
#         task_detail_form = TaskDetailModelForm(request.POST, request.FILES)

#         if task_form.is_valid() and task_detail_form.is_valid():
#             task = task_form.save()
#             task_detail = task_detail_form.save(commit=False)
#             task_detail.task = task
#             task_detail.save()

#             messages.success(request, "Task Created Successfully")
#             return redirect('create-task')

#     else:
#         task_form = TaskModelForm()
#         task_detail_form = TaskDetailModelForm()

#     context = {
#         "task_form": task_form,
#         "task_detail_form": task_detail_form
#     }
#     return render(request, "task_form.html", context)


@login_required
@permission_required("tasks.add_task",login_url='no-permission')
def create_task(request):
    # employees= Employees.objects.all()
    # # form =TaskForm(employees={"name":"johon","id":1})
    # task_form =TaskModelForm(request.POST)
    # task_detail_form=TaskDetailModelForm(request.POST, request.FILES)

    if request.method =="POST":
        task_form =TaskModelForm(request.POST)
        task_detail_form=TaskDetailModelForm(request.POST, request.FILES)
        form = TaskModelForm(request.POST)
        if task_form.is_valid() and task_detail_form.is_valid():
            """for django form data"""
            '''for django  form data'''
            if not task.project:
                task.project = default_project
            # form.save()
            task=task_form.save()
            task_detail=task_detail_form.save(commit=False)
            task_detail.task=task
            task_detail.save()
            # return render(request,'task_form.html',{"form":TaskModelForm(),"message":"task added sucessfully"})
            messages.success(request,"Task Created Successfully")
            return redirect('create-task')
    else:
        task_form = TaskModelForm()
        task_detail_form = TaskDetailModelForm()
           
    context ={"task_form" : task_form,"task_detail_form":task_detail_form}
    return render(request,"task_form.html",context)
# @method_decorator(decorators, name="dispatch")
class CreateTask(LoginRequiredMixin,PermissionRequiredMixin,ContextMixin,View):
    """For creating Task"""
    permission_required='tasks.add_task'
    # login_url='no-permission'
    login_url='/sign-in/'
    template_name='task_form.html'

    def get_context_data(self, **kwargs):
        context=super().get_context_data(**kwargs)
        context['task_form']=kwargs.get('task_form',TaskModelForm())
        context['task_detail_form']=kwargs.get('task_detail_form',TaskDetailModelForm())
        return context
    def get(self,request,*args, **kwargs):
        print("CreateTask GET CALLED, user:", request.user)
        task_form =TaskModelForm()
        task_detail_form=TaskDetailModelForm()
        # context ={"task_form" : task_form,"task_detail_form":task_detail_form}
        # return render(request,"task_form.html",context)
        context=self.get_context_data()
        return render(request,self.template_name,context)

    def post(self,request,*args, **kwargs):
        task_form =TaskModelForm(request.POST)
        task_detail_form=TaskDetailModelForm(request.POST, request.FILES)
        form = TaskModelForm(request.POST)

        if not Project.objects.exists():
            Project.objects.create(
                name="Default Project",
                start_date=date.today(),
                description="Auto created project"
            )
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
            context=self.get_context_data(task_form=task_form,task_details_form=task_detail_form)
            return redirect('create-task')
def update_task(request,id):
    task=Task.objects.get(id=id)
    # employees= Employees.objects.all()
    # # form =TaskForm(employees={"name":"johon","id":1})
    task_form =TaskModelForm(instance=task)
    if task.details:
        task_detail_form=TaskDetailModelForm(instance=task.details)

    if request.method =="POST":
        task_form =TaskModelForm(request.POST,instance=task)
        task_detail_form=TaskDetailModelForm(request.POST,request.FILES,instance=task.details)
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
            messages.success(request,"Task Updated Successfully")
            return redirect('update-task',id)
           
    context ={"task_form" : task_form,"task_detail_form":task_detail_form}
    return render(request,"task_form.html",context)
class UpdateTask(UpdateView):
    model=Task
    form_class=TaskModelForm
    template_name='task_form.html'
    context_object_name='task'
    pk_url_kwarg='id'

    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        context['task_form']=self.get_form()
        # task=self.get_object()

        if hasattr(self.object,'details') and self.object.details:
            context['task_detail_form']=TaskDetailModelForm(instance=self.object.details)
        else:
            context['task_detail_form']=TaskDetailModelForm()
        return context
    def post(self,request,*args, **kwargs):
        self.object=self.get_object()
        task_form=TaskModelForm(request.POST,instance=self.object)
        task_detail_form=TaskDetailModelForm(request.POST,request.FILES,instance=getattr(self.object,'details',None))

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
            return redirect('update-task',self.object.id)
        return redirect('update-task',self.object.id)
           
decorators=[login_required,permission_required("tasks.delete_task",login_url='no-permission')]
# @login_required
# @permission_required("tasks.delete_task",login_url='no-permission')
def delete_task(request,id):
    if request.method=='POST':
        task=Task.objects.get(id=id)
        task.delete()
        messages.success(request,'task deleted successfully')
        return redirect('manager-dashboard')
    else:
        messages.success(request,'task deleted Error')
        return redirect('manager-dashboard')
    
class TaskDeleteView(LoginRequiredMixin,UserPassesTestMixin,DeleteView):
    model=Task
    template_name='tasks/task_confirm_delete.html'
    success_url=reverse_lazy('manager-dashboard')

    def delete(self,request,*args, **kwargs):
        messages.success(request,"Task delete successfully")
        return super().delete(request,*args,**kwargs)
    def test_func(self):
        # return super().test_func()
        task=self.get_object()
        return self.request.user.is_staff or task.assigned_to==self.request.user
@login_required
@permission_required("tasks.view_task",login_url='no-permission')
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

class ProjectTaskView(LoginRequiredMixin,PermissionRequiredMixin,ListView):
    model=Project
    template_name="show_task.html"
    context_object_name="tasks"
    permission_required="tasks.view_task"
    def get_queryset(self):
        return Project.objects.annotate(num_task=Count('task')).order_by('num_task')
view_decorators=[login_required,permission_required("projects.view_project",login_url='no-permission')]
@method_decorator(view_decorators,name='dispatch')
class ViewTask(ListView):
    model=Project
    context_object_name='tasks'
    template_name='show_task.html'

    def get_queryset(self):
        queryset=Project.objects.annotate(num_task=Count('task')).order_by('num_task')
        return queryset

@login_required
@permission_required("tasks.view_task",login_url="")
def task_details(request,task_id):
    task=Task.objects.get(id=task_id)
    status_choices=Task.STATUS_CHOICES

    if request.method =='POST':
        select_status=request.POST.get('task_status')
        print(select_status)
        task.status=select_status
        task.save()
        return redirect('task-details',task.id)
    return render(request,'task_details.html',{"task":task,'status_choices': status_choices})

class TaskDetail(DetailView):
    model=Task
    template_name='task_details.html'
    context_object_name='task'
    pk_url_kwarg='task_id'
    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        context['status_choices']=Task.STATUS_CHOICES
        return context
    def post(self,request,*args, **kwargs):
        task=self.get_object()
        selected_status=request.POST.get('task_status')
        # select_status=request.POST.get('task_status')
        print(selected_status)
        task.status=selected_status
        task.save()
        return redirect('task-details',task.id)
    
@login_required
def dashboard(request):
    if is_manager(request.user):
        return redirect('manager-dashboard')
    elif is_employee(request.user):
        return redirect('user-dashboard')
    elif is_admin(request.user):
        return redirect('admin-dashboard')

    return redirect('no-permission')


class DashboardView(LoginRequiredMixin, RedirectView):
    permanent = False
    login_url = 'sign-in'

    def get_redirect_url(self, *args, **kwargs):
        user = self.request.user
        if is_manager(user):
            return '/manager-dashboard/'   
            # return '/user-dashboard/'      
        elif is_admin(user):
            return '/admin-dashboard/'  
        else:
            return '/no-permission/'
