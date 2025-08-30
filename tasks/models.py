from django.db import models
from django.conf import settings
from django.contrib.auth.models import User

# from django.db.models.signals import post_save,m2m_changed,pre_save,post_delete
# from django.dispatch import receiver
# from django.core.mail import send_mail

# class Task(models.Model):
#     title= models.CharField(max_length=250)
#     description= models.TextField()
#     due_date= models.DateField()
#     is_completed= models.BooleanField(default=False)
#     create_at= models.DateTimeField(auto_now_add=True)
#     update_at= models.DateTimeField(auto_now=True)
class Employees(models.Model):
    name=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    def __str__(self):
        return self.name
class Project(models.Model):
    name=models.CharField(max_length=100)
    description=models.TextField(blank=True,null=True)
    start_date=models.DateField()
    def __str__(self):
        return self.name

class Task(models.Model):
    STATUS_CHOICES=[
        ('PENDING','Pending'),
        ('IN_PROGRESS','In Progress'),
        ('COMPLETED','Completed'),
        ('TOTAL','Total')
    ]
    project=models.ForeignKey(
        "Project",
        on_delete=models.CASCADE,
        # on_delete=models.DO_NOTHING,
        # default=1
        null=True,
        blank=True
    )
    # assigned_to =models.ManyToManyField(Employees,related_name='tasks')
    assigned_to =models.ManyToManyField(settings.AUTH_USER_MODEL,related_name='tasks')
    title=models.CharField(max_length=250)
    description=models.TextField()
    due_date =models.DateField()
    status=models.CharField(max_length=15,choices=STATUS_CHOICES,default="PENDING")
    is_completed=models.BooleanField(default=False)
    created_at= models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    def __str__(self):
        return self.title

class TaskDetail(models.Model):
    High='H'
    Medium='M'
    Low='L'
    PRIORITY_OPTIONS =(
        ('H','High'),
        ('M','Medium'),
        ('L','Low')
    )
    # std_id=models.CharField(max_length=250,primary_key=True)
    task=models.OneToOneField(Task,on_delete=models.DO_NOTHING,
      related_name='details'
    )
    asset=models.ImageField(upload_to='tasks_asset',blank=True,null=True)
    assigned_to=models.CharField(max_length=100)
    priority =models.CharField(max_length=6,choices=PRIORITY_OPTIONS,default='L')
    notes=models.TextField(blank=True,null=True)
    def __str__(self):
        return f"Details form Task {self.task.title}"

#signals
# @receiver(m2m_changed, sender=Task.assigned_to.through)
# def notify_employees_on_task_creation(sender,instance,action,**kwargs):
#     if action =='post_add':

#         print(instance,instance.assigned_to.all())
#         # if created:
#         assigned_emails=[emp.email for emp in instance.assigned_to.all()]
#         # print('sender',sender)
#         # print('instance',instance)
#         # print(kwargs)
#         # instance.is_completed=True
#         # instance.save()
#         send_mail(


#             "New Task assigned",
#             f"You have been assigned to the task:{instance.title}",
#             "mdmahamudhasannoman@gmail.com",
#             assigned_emails,
#             fail_silently=False,
#         )

# @receiver(post_delete,sender=Task)
# def delete_associate_details(sender,instance,**kwargs):
#     if instance.details:
#         print(isinstance)
#         instance.details.delete()
#         print("Deleted successfully")


