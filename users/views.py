from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth import login,authenticate,logout
from users.form import RegisterFrom,CustomRegistrationForm

# Create your views here.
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
            form.save()
            # if password==confirm_password:
            #     User.objects.create(username=username,password=password)
            # else:
            #     print("password are not same")


    return render(request,'registration/register.html',{"form":form})

def sign_in(request):
    if request.method=='POST':
        username=request.POST.get('username')
        password=request.POST.get('password')

        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('home')
        print(request.POST)
    return render(request,'registration/login.html')

def sign_out(request):
    if request.method =='POST':
        logout(request)
        return redirect('sign-in')