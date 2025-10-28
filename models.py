from django.db import models

# Create your models here.
class Course(models.Model):
    code=models.CharField(max_length=64)

    def __str__(self):
        return f"{self.code}"
    
class Student(models.Model):
    fname=models.CharField(max_length=64)
    lname=models.CharField(max_length=64)
    email=models.CharField(max_length=128)
    courses=models.ManyToManyField(Course, related_name="students")

    def __str__(self):
        return f"{self.fname} {self.lname} {self.email} "


    





