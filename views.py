from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .models import Student, Course
from .forms import StudentForm, CourseForm, AddCourseToStudentForm
from django.http import Http404

def students(request):

    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse('lab6:students'))
        else:
            students = Student.objects.all()
            context = {
                'students': students, 
                'form': form, # Pass the form back so user can see errors
                'message': "Invalid data"
            }
            return render(request, 'lab6/students.html', context)
    else:
        # 1. Retrieve ALL students for the list
        students = Student.objects.all()
        
        # 2. Initialize an empty form for new student creation
        form = StudentForm() 
        
        context = {
            'students': students, # This is the list of ALL students
            'form': form, # This is the empty form
        }
        return render(request, 'lab6/students.html', context)

def courses(request):
   
    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect(reverse('lab6:courses'))
        else:
            courses = Course.objects.all()
            context = {
                'courses': courses,
                'form': form, # Return the form with errors
            }
            return render(request, 'lab6/courses.html', context)

    else:

        courses = Course.objects.all().order_by('code') 
        
        # Initialize an empty form for new course creation
        form = CourseForm()

        context = {
            # The key 'courses' must match the variable name used in the template loop
            'courses': courses, 
            'form': form,
        }
        return render(request, 'lab6/courses.html', context)

# 3. "details" path (New)
def details(request, pk):
    
    try:
        s= Student.objects.get(pk=pk)
    except Student.DoesNotExist:
        raise Http404("Student not found")

    enrolled= s.courses.all()
    available= Course.objects.exclude(students=s).all()

    if request.method == 'POST':
        form = AddCourseToStudentForm(request.POST)
        form.fields['course'].queryset = available
        
        if form.is_valid():
            course_to_add = form.cleaned_data['course']
            s.courses.add(course_to_add)
            return redirect(reverse('lab6:details', kwargs={'pk': pk}))
    else:
        form = AddCourseToStudentForm()
        form.fields['course'].queryset = available
        
    context = {
        'student': s,
        'form': form,
    }
    return render(request, 'lab6/details.html', context)
