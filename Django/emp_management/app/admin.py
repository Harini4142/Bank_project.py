from django.contrib import admin
from .models import Employee, Department


# Register your models here.
@admin.register(Department)#register dept model
class DepartmentAdmin(admin.ModelAdmin):
    list_display=('id','name')
#register emp model
@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display=('id','name','email','salary','department')
    list_filter=('department',)
    list_fields=('name','email')
