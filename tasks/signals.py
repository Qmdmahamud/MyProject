from django.db.models.signals import post_save,m2m_changed,pre_save,post_delete
from django.dispatch import receiver
from django.core.mail import send_mail
from tasks.models import Task


@receiver(m2m_changed, sender=Task.assigned_to.through)
def notify_employees_on_task_creation(sender,instance,action,**kwargs):
    if action =='post_add':

        print(instance,instance.assigned_to.all())
        # if created:
        assigned_emails=[emp.email for emp in instance.assigned_to.all()]
        # print('sender',sender)
        # print('instance',instance)
        # print(kwargs)
        # instance.is_completed=True
        # instance.save()
        send_mail(


            "New Task assigned",
            f"You have been assigned to the task:{instance.title}",
            "mdmahamudhasannoman@gmail.com",
            assigned_emails,
            fail_silently=False,
        )

@receiver(post_delete,sender=Task)
def delete_associate_details(sender,instance,**kwargs):
    if instance.details:
        print(isinstance)
        instance.details.delete()
        print("Deleted successfully")