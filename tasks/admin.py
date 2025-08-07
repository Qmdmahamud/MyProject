from django.contrib import admin
from tasks.models import Task,TaskDetail,Employees,Project

admin.site.register(Task)
admin.site.register(TaskDetail)
admin.site.register(Employees)
admin.site.register(Project)

# Register your models here.
