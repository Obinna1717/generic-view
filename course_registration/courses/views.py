from django.urls import reverse_lazy
from django.views.generic import (
    ListView,
    CreateView,
    UpdateView,
    DeleteView
)

from .models import Course, Student
from .forms import StudentRegistrationForm


class CourseListView(ListView):
    model = Course
    template_name = 'courses/course_list.html'
    context_object_name = 'courses'


class CourseCreateView(CreateView):
    model = Course
    fields = ['course_name', 'course_code', 'course_unit']
    template_name = 'courses/course_form.html'
    success_url = reverse_lazy('course_list')


class CourseUpdateView(UpdateView):
    model = Course
    fields = ['course_name', 'course_code', 'course_unit']
    template_name = 'courses/course_form.html'
    success_url = reverse_lazy('course_list')


class CourseDeleteView(DeleteView):
    model = Course
    template_name = 'courses/course_confirm_delete.html'
    success_url = reverse_lazy('course_list')


class RegisterStudentView(CreateView):
    model = Student
    form_class = StudentRegistrationForm
    template_name = 'courses/register_student.html'
    success_url = reverse_lazy('student_list')


class StudentListView(ListView):
    model = Student
    template_name = 'courses/student_list.html'
    context_object_name = 'students'