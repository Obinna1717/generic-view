from django.db import models


class Course(models.Model):

    course_name = models.CharField(max_length=100)
    course_code = models.CharField(max_length=20)
    course_unit = models.IntegerField()

    def __str__(self):
        return self.course_name


class Student(models.Model):

    student_name = models.CharField(max_length=100)
    matric_number = models.CharField(max_length=50)
    courses = models.ManyToManyField(Course)

    def __str__(self):
        return self.student_name