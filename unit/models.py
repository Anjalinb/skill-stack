from django.db import models

from section.models import Module

from accounts.models import User

class Lesson(models.Model):

    title=models.CharField(max_length=200)

    description=models.TextField()

    video_url=models.URLField()

    duration=models.CharField(max_length=200)

    module=models.ForeignKey(Module,on_delete=models.CASCADE)

    lesson_no=models.PositiveIntegerField(default=0)

    created_at=models.DateTimeField(auto_now_add=True)

    updated_at=models.DateTimeField(auto_now=True)

    trainer=models.ForeignKey(User,on_delete=models.CASCADE)

    def __str__(self):

        return self.title

    def save(self,*args,**kwargs):

        if self._state.adding:

            last_lesson_obj=Lesson.objects.filter(module=self.module).last()

            if last_lesson_obj:

                self.lesson_no=last_lesson_obj.lesson_no+1

            else:

                self.lesson_no=1

        return super().save(*args,**kwargs)
    