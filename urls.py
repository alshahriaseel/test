from django.urls import path
from . import views

app_name = 'lab6'

urlpatterns = [
    # 1. "students" path (List Students and Add Student)
    path('students/', views.students, name='students'),
    
    # 2. "courses" path (List Courses and Add Course)
    path('courses/', views.courses, name='courses'),
    
    # 3. "details" path (Student Detail and Add Course to Student)
    # Using 'pk' (Primary Key, which is an integer)
    path('details/<int:pk>/', views.details, name='details'), 
]