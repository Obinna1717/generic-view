from django.urls import path
from .views import (
    CourseCreateView,
    CourseListView,
    CourseUpdateView,
    CourseDeleteView,
    RegisterStudentView,
    StudentListView
)

urlpatterns = [
    path('', CourseListView.as_view(), name='course_list'),
    
    path(
    'students/',
    StudentListView.as_view(),
    name='student_list'
    ),

    path('create/', CourseCreateView.as_view(), name='course_create'),

    path('update/<int:pk>/',
         CourseUpdateView.as_view(),
         name='course_update'),

    path('delete/<int:pk>/',
         CourseDeleteView.as_view(),
         name='course_delete'),

    path('register/',
         RegisterStudentView.as_view(),
         name='register_student'),
]
