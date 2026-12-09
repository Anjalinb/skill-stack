from django.db import models
from accounts.models import User
from programs.models import Course

class Review(models.Model):

    course=models.ForeignKey(Course,on_delete=models.CASCADE)
    description=models.TextField()
    rating=models.PositiveIntegerField()
    student=models.ForeignKey(User,on_delete=models.CASCADE)

