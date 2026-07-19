from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm


# 🏠 Index Page
def index(request):
    return render(request, 'myapp1/index.html')


# ➕ Add / Post student marks
def stud_post(request):
    message = ""
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)  # Don't save yet

            # Extract marks
            m1, m2, m3 = student.m1, student.m2, student.m3

            # Validation
            if any(mark < 0 for mark in [m1, m2, m3]):
                message = "❌ Marks cannot be negative."
            elif any(mark > 100 for mark in [m1, m2, m3]):
                message = "❌ Marks cannot exceed 100."
            else:
                # Derived fields
                student.total = m1 + m2 + m3
                student.average = student.total / 3
                student.result = "PASS" if (m1 >= 50 and m2 >= 50 and m3 >= 50) else "FAIL"

                # Save to DB
                student.save()
               #return redirect('display', register_no=student.register_no)
                return redirect(f'/display/{student.register_no}/')
        else:
            message = "Invalid form data. Please check input."
    else:
        form = StudentForm()

    return render(request, 'myapp1/stud_post.html', {'form': form, 'message': message})


# 📋 Display one student’s result
def display(request, register_no):
    student = get_object_or_404(Student, register_no=register_no)
    return render(request, 'myapp1/display.html', {'student': student})


# 📚 Archive — list all students
def archive(request):
    students = Student.objects.all().order_by('-total')
    return render(request, 'myapp1/archieve.html', {'students': students})












'''from django.shortcuts import render, redirect # using .save(commit=False)
from .models import Student
from .forms import StudentForm

def stud_post(request):
    message = ""
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)  # Don't save yet

            # Extract marks
            m1 = student.m1
            m2 = student.m2
            m3 = student.m3

            # Validation
            if any(mark < 0 for mark in [m1, m2, m3]):
                message = "❌ Marks cannot be negative."
            elif any(mark > 100 for mark in [m1, m2, m3]):
                message = "❌ Marks cannot exceed 100."
            else:
                # Derived fields
                student.total = m1 + m2 + m3
                student.average = student.total / 3
                student.result = "PASS" if (m1 >= 50 and m2 >= 50 and m3 >= 50) else "FAIL"

                # Now save to DB
                student.save()
                return render(request, 'students/display.html', {'student': student})
        else:
            message = "Invalid form data. Please check input."
    else:
        form = StudentForm()

    return render(request, 'myapp1/stud_post.html', {'form': form, 'message': message})'''





'''from django.shortcuts import render, redirect # by using orm query
from .models import Student
from .forms import StudentForm

def stud_post(request):
    message = ""
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            m1 = form.cleaned_data['m1']
            m2 = form.cleaned_data['m2']
            m3 = form.cleaned_data['m3']

            # Validation
            if any(mark < 0 for mark in [m1, m2, m3]):
                message = "Marks cannot be negative."
            elif any(mark > 100 for mark in [m1, m2, m3]):
                message = "Marks cannot exceed 100."
            else:
                total = m1 + m2 + m3
                avg = total / 3
                result = "PASS" if (m1 >= 50 and m2 >= 50 and m3 >= 50) else "FAIL"

                # Create the Student record manually
                Student.objects.create(
                    register_no=form.cleaned_data['register_no'],
                    name=form.cleaned_data['name'],
                    m1=m1,
                    m2=m2,
                    m3=m3,
                    total=total,
                    average=avg,
                    result=result
                )

                # Fetch latest student to show result
                student = Student.objects.get(register_no=form.cleaned_data['register_no'])
                return render(request, 'students/display.html', {'student': student})

        else:
            message = "Invalid input! Please fill the form correctly."
    else:
        form = StudentForm()

    return render(request, 'students/stud_post.html', {'form': form, 'message': message})'''
