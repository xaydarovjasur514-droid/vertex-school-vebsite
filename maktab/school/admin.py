from django.contrib import admin

from .models import Student, Teacher


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'subject']
    search_fields = ['first_name', 'last_name']


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['first_name', 'last_name', 'grade', 'teacher']
    list_filter = ['grade']
    search_fields = ['first_name', 'last_name']
