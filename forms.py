from django import forms
from .models import Student, Course

# --- Student Form ---
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ['fname', 'lname', 'email']
        widgets = {
            # Adding placeholders helps match the appearance in the image
            'first_name': forms.TextInput(attrs={'placeholder': 'First Name'}),
            'last_name': forms.TextInput(attrs={'placeholder': 'Last Name'}),
            'email': forms.TextInput(attrs={'placeholder': 'Email'}),
        }
# --- Course Form ---
class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ['code']
        labels = {
            'code': 'Course Name' 
        }
        widgets = {
            'code': forms.TextInput(attrs={'placeholder': 'Course Name'}),
        }


class AddCourseToStudentForm(forms.Form):
    course = forms.ModelChoiceField(
        queryset=Course.objects.all(),
        label="Select a course to register",
        empty_label="--- Select Course ---"
    )