from django.urls import path

from . import views

urlpatterns = [
    path('teachers/', views.teacher_list),
    path('students/', views.student_list),
]
