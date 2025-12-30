from django.shortcuts import render, redirect, get_object_or_404
from .models import Employee
from .forms import EmployeeForm

# Show employee list:-----
def employee_list(request):
    employee= Employee.objects.all()
    return render(request, 'employee_list.html', {'employee': employee})
# Create new employee/add emp view:-----
def employee_create(request):
    if request.method == "POST":
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form = EmployeeForm()

    return render(request, 'emp_form.html', {'form': form})
#edit emp view:-----
def employee_edit(request,id):
    employee= get_object_or_404(Employee,id=id)

    if request.method=='POST':
        form=EmployeeForm(request.POST,instance=employee)
        if form.is_valid():
            form.save()
            return redirect('employee_list')
    else:
        form=EmployeeForm(instance=employee)
    return render(request,'emp_form.html',{'form':form})
