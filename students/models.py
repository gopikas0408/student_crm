# Create your models here.
from django.db import models

# Student Model
class Student(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)

    def __str__(self):
        return self.name


# Course Model
class Course(models.Model):
    course_name = models.CharField(max_length=100)
    batch = models.CharField(max_length=50)
    start_date = models.DateField()
    duration = models.IntegerField()
    fees = models.DecimalField(max_digits=10, decimal_places=2)
    trainer_name = models.CharField(max_length=100)

    def __str__(self):
        return self.course_name


# Enrollment Model
class Enrollment(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrollment_date = models.DateField()
    payment_status = models.CharField(max_length=20, choices=[
        ('Paid', 'Paid'),
        ('Pending', 'Pending')
    ])

    def __str__(self):
        return f"{self.student} - {self.course}"