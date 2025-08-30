
from django.urls import path,include
from core.views import home,no_permission
from tasks.views import ViewTask,TaskDetail,UpdateTask,manager_dashboard,dashboard,task_details,user_dashboard,test,create_task,view_task,update_task,delete_task,Gretings,HiGreatings,CreateTask
from django.contrib.auth.views import LoginView
from tasks.views import TaskDeleteView,DashboardView

urlpatterns=[
    path('manager_dashboard/',manager_dashboard,name="manager-dashboard"),
    path('user_dashboard/',user_dashboard),
    path('test/',test),
    # path('create_task/',create_task,name='create-task'),
    path('create_task/',CreateTask.as_view(),name='create-task'),
    # path('view_task/',view_task,name='view-task'),
    path('view_task/',ViewTask.as_view(),name='view-task'),
    # path('update_task/<int:id>/',update_task,name='update-task'),
    path('update_task/<int:id>/',UpdateTask.as_view(),name='update-task'),
    # path('task/<int:task_id>/details',task_details,name='task-details'),
    path('task/<int:task_id>/details',TaskDetail.as_view(),name='task-details'),
    # path('delete_task/<int:id>/',delete_task,name='delete-task'),
    path('delete_task/<int:id>/',TaskDeleteView.as_view(),name='delete-task'),
    path('home/',home,name='home'),
    path('no-permission/',no_permission,name='no-permission'),
    path('gretings/',Gretings.as_view(),name='gretings'),
    path('higretings/',HiGreatings.as_view(gretings="Good Morning everyone"),name='higretings'),
    # path('dashboard/', dashboard, name='dashboard'),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
]