from django.db import models

class Employee(models.Model):

    DEPARTMENT_CHOICES = [
        ('HR', 'HR'),
        ('IT', 'IT'),
        ('Finance', 'Finance'),
        ('Sales', 'Sales'),
        ('Marketing', 'Marketing'),
    ]

    name = models.CharField(max_length=100)
    age = models.IntegerField()
    salary = models.FloatField()
    post = models.CharField(max_length=100)
    experience = models.IntegerField()
    department = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES, default='HR')
    join_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name