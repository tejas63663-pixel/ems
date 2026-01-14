from django.shortcuts import render, redirect
from .models import Employee

def dashboard(request):
    return render(request, 'employees/dashboard.html')

def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employees/employee_list.html', {'employees': employees})

def add_employee(request):
    if request.method == "POST":
        Employee.objects.create(
            name=request.POST.get('name'),
            role=request.POST.get('role'),
            email=request.POST.get('email'),
            department=request.POST.get('department'),
        )
        return redirect('/employees/')
    return render(request, 'employees/add_employee.html')

def profile(request):
    return render(request, 'employees/profile.html')

def about(request):
    return render(request, 'employees/about.html')
