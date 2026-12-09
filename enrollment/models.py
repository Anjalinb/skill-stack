from django.db import models
from accounts.models import User
from programs.models import Course

class Enrollment(models.Model):

    STATUS_CHOICES=[
        ('Enrolled','Enrolled'),
        ('Completed','Completed'),
        ('Cancelled','Cancelled')
    ]

    student=models.ForeignKey(User,on_delete=models.CASCADE)

    course=models.ForeignKey(Course,on_delete=models.CASCADE)

    enrollment_date=models.DateField(auto_now_add=True)

    status=models.CharField(max_length=200,choices=STATUS_CHOICES,default='Enrolled')


