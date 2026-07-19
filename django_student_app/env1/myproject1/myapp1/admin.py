from django.contrib import admin

# Register your models here.
from .models import Student

class Studentadmin(admin.ModelAdmin):
    list_display=('register_no', 'name', 'm1', 'm2', 'm3','total','average','result')
    ordering=['-total']
    search_fields=('register_no','name')
admin.site.register(Student,Studentadmin)
