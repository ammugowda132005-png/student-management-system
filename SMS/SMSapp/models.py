from django.db import models

class Student(models.Model):
    SL = models.IntegerField()
    Name = models.CharField(max_length=50)
    Class = models.CharField(max_length=50)
    Academic_Year = models.IntegerField()
    Admission_ID = models.CharField(max_length=50)
    Admission_Date = models.DateField()

def __str__(self):
    return self.Name



