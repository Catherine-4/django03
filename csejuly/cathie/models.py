from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.TextField()
    student_id = models.CharField(max_length=50)
    course_unit = models.TextField()
    status = models.BooleanField(default=True)
    date = models.DateField()
