from django.db import models
from accounts.models import User
from section.models import Module

class Task(models.Model):

    title=models.CharField(max_length=200)

    description=models.TextField()

    trainer=models.ForeignKey(User,on_delete=models.CASCADE)

    module=models.ForeignKey(Module,on_delete=models.CASCADE)

    task_no=models.PositiveIntegerField(default=0)

    def __str__(self):

        return self.title

    def save(self,*args,**kwargs):

        if self._state.adding:

            last_task_obj=Task.objects.filter(module=self.module).last()

            if last_task_obj:

                self.task_no=last_task_obj.task_no+1

            else:

                self.task_no=1

        return super().save(*args,**kwargs)
                



