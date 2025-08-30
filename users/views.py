from django.contrib.auth.models import User,Group
from django.shortcuts import render,redirect,HttpResponse
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login,authenticate,logout
from users.form import RegisterFrom,CustomRegistrationForm,AssignedRoleForm,CreateGroupForm,PasswordChangeForm,CustomPasswordChangeForm,CustomPasswordRestForm,CustomPasswordResetConfirmForm,EditProfileForm
from django.contrib import messages
from django.contrib.auth.forms import AuthenticationForm
from users.form import LoginForm
from django.contrib.auth.tokens import default_token_generator
from django.contrib.auth.decorators import login_required,user_passes_test
from django.db.models import Prefetch
from django.views.generic import TemplateView,UpdateView,ListView

from django.contrib.auth.views import LoginView, LogoutView,PasswordChangeDoneView,PasswordChangeView,PasswordResetView,PasswordResetConfirmView
from django.urls import reverse_lazy
from django.contrib.auth import get_user_model
# from users.models import UserProfile 
from django.views.decorators.csrf import csrf_protect
from django.contrib.auth.views import LogoutView
from django.contrib.auth.mixins import UserPassesTestMixin


User=get_user_model()


# Create your views here.
def is_admin(user):
    return user.groups.filter(name="admin").exists()
# class AdminDashboardView(UserPassesTestMixin,ListView):
#     model=User
#     template_name="admin/dashboard.html"
#     context_object_name="users"
#     login_url='no-permission'

#     def test_func(request,self):
#         return self.request.user.groups.filter(name="admin").exists()
# is_admin=AdminDashboardView
def sign_up(request):
    # if request.method=='GET':
    form=CustomRegistrationForm()
    if request.method=='POST':
        form=CustomRegistrationForm(request.POST)
        if form.is_valid():
            # print(form.cleaned_data)
            # form.save()
            # username=form.cleaned_data.get('username')
            # password=form.cleaned_data.get('password1')
            # confirm_password=form.cleaned_data.get('password2')
            users=form.save(commit=False)
            print("user",users)
            users.set_password(form.cleaned_data.get('password1'))
            users.is_active=False
            users.save()
            messages.success(request,'A conformation mail sent. Please check your email')
            return redirect('sign-in')
            # if password==confirm_password:
            #     User.objects.create(username=username,password=password)
            # else:
            #     print("password are not same")


    return render(request,'registration/register.html',{"form":form})
@csrf_protect
def sign_in(request):
    # form=AuthenticationForm()
    form=LoginForm()
    if request.method=='POST':
        form=LoginForm(data=request.POST)
        if form.is_valid():
           
            user=form.get_user()
            login(request,user)
            return redirect('home')
        # username=request.POST.get('username')
        # password=request.POST.get('password')

        # user=authenticate(request,username=username,password=password)
        # if user is not None:
        #     login(request,user)
        #     return redirect('home')
        # print(request.POST)
    return render(request,'registration/login.html',{'form':form})
class CustomLoginView(LoginView):
    form_class=LoginForm
    def get_success_url(self):
        next_url=self.request.GET.get('next')
        return next_url if next_url else super().get_success_url()
@login_required
def sign_out(request):
    if request.method =='POST':
        logout(request)
    return redirect('sign-in')


# @method_decorator(csrf_protect)
# @method_decorator(never_cache)
# class SignOut(LogoutView):
#     next_page='sign-in'
    
#     def dispatch(self, request, *args, **kwargs):
#         if request.method!='POST':
#             return redirect('sign-in')
#         return super().dispatch(request, *args, **kwargs)

class SignOut(LogoutView):
    next_page='sign-in'
    
    def dispatch(self, request, *args, **kwargs):
        if request.method!='POST':
            return redirect('sign-in')
        return super().dispatch(request, *args, **kwargs)



""""
class EditProfileView(UpdateView):
    model=User
    form_class=EditProfileForm
    template_name='accounts/update_profile.html'
    context_object_name='form'

    def get_object(self):
        # return super().get_object(self.request.user)
        return self.request.user
    def get_form_kwargs(self):
        kwargs= super().get_form_kwargs()
        kwargs['userprofile']=UserProfile.objects.get(user=self.request.user)
        return kwargs
    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        user_profile =UserProfile.objects.get(user=self.request.user)
        context['form']=self.form_class(instance=self.object,userprofile=user_profile)
        return context

    def form_valid(self, form):
        form.save(commit=True)
        return redirect('profile')
"""

class EditProfileView(UpdateView):
    model=User
    form_class=EditProfileForm
    template_name='accounts/update_profile.html'
    context_object_name='form'

    def get_object(self):
        # return super().get_object(self.request.user)
        return self.request.user
    # def get_form_kwargs(self):
    #     kwargs= super().get_form_kwargs()
    #     kwargs['userprofile']=UserProfile.objects.get(user=self.request.user)
    #     return kwargs
    # def get_context_data(self, **kwargs):
    #     context= super().get_context_data(**kwargs)
    #     user_profile =UserProfile.objects.get(user=self.request.user)
    #     context['form']=self.form_class(instance=self.object,userprofile=user_profile)
    #     return context

    def form_valid(self, form):
        form.save()
        return redirect('profile')
    
class ProfileView(TemplateView):
    template_name='accounts/profile.html'

    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        user=self.request.user
        context['username']=user.username
        context['email']=user.email
        context['name']=user.get_full_name()
        context['bio']=user.bio
        context['profile_image']=user.profile_image
        context['member_since']=user.date_joined
        context['last_login']=user.last_login
        return context
def active_user(request,user_id,token):
    try:
        user=User.objects.get(id=user_id)
        if default_token_generator.check_token(user,token):
            user.is_active=True
            user.save()
            return redirect('sign-in')
        else:
            return HttpResponse('Invalid id or username')
    except User.DoesNotExist:
        return HttpResponse('user not found')
@user_passes_test(is_admin,login_url='no-permission')    
def admin_dashboard(request):
    users=User.objects.prefetch_related(Prefetch('groups',queryset=Group.objects.all(),to_attr='all_groups')).all()
    print(users)
    for user in users:
        if user.all_groups:
            user.group_name=user.all_groups[0].name
        else:
            user.group_name='No Group Assigned'

    return render(request,'admin/dashboard.html',{"users":users})
def assign_role(request,user_id):
    user=User.objects.get(id=user_id)
    form=AssignedRoleForm()

    if request.method=='POST':
        form=AssignedRoleForm(request.POST)
        if form.is_valid():
            role=form.cleaned_data.get('role')
            if role:
                user.groups.clear()
                user.groups.add(role)
                messages.success(request,f"User {user.username} has been assigned to the {role.name} role")
                return redirect('admin-dashboard')
    return render(request,'admin/assign_role.html',{"form":form})


def create_group(request):
    form=CreateGroupForm()
    if request.method=='POST':
        form=CreateGroupForm(request.POST)
        if form.is_valid():
            group=form.save()
            messages.success(request,f'Group {group.name} has been created successfully')
            return redirect('create-group')
    return render(request,'admin/create_group.html',{"form":form})

def group_list(request):
    groups=Group.objects.prefetch_related("permissions").all()
    return render(request,'admin/group_list.html',{'groups':groups})

# class GroupList(ListView):
#     model=Group
#     template_name='admin/group_list.html'
#     context_object_name='groups'

#     def get_queryset(self):
#         # Prefetch
#         return Group.objects.prefetch_related("permissions").all()
    
class GroupList(ListView):
    model=Group
    template_name='admin/group_list.html'
    context_object_name='groups'

    def get_queryset(self):
        # Prefetch
        return Group.objects.prefetch_related("permissions").all()
    
class ChangePassword(PasswordChangeView):
    template_name='accounts/password_change.html'
    form_class=CustomPasswordChangeForm

class CustomPasswordResetView(PasswordResetView):
    form_class=CustomPasswordRestForm
    template_name='registration/reset_password.html'
    success_url=reverse_lazy('sign-in')
    html_email_template_name='registration/reset_email.html'
    def get_context_data(self, **kwargs):
        context= super().get_context_data(**kwargs)
        context['protocol']='https' if self.request.is_secure() else 'http'
        context['domain']=self.request.get_host()
        print(context)
        return context

    def form_valid(self, form):
        messages.success(self.request,'A Rest email sent .Please check your email')
        return super().form_valid(form)
    
class CustomPasswordResetConfirmView(PasswordResetConfirmView):
    form_class=CustomPasswordResetConfirmForm
    template_name='registration/reset_password.html'
    success_url=reverse_lazy('sign-in')

    def form_valid(self, form):
        messages.success(self.request,'Password has been reset successfully')
        return super().form_valid(form)
    