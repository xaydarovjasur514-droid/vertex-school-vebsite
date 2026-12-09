from django.http import JsonResponse

from .models import Student, Teacher


def photo_url(request, photo):
    return request.build_absolute_uri(photo.url) if photo else None


def teacher_list(request):
    teachers = [
        {
            'id': teacher.id,
            'name': str(teacher),
            'subject': teacher.subject,
            'photo': photo_url(request, teacher.photo),
        }
        for teacher in Teacher.objects.all()
    ]
    return JsonResponse({'teachers': teachers})


def student_list(request):
    students = [
        {
            'id': student.id,
            'name': str(student),
            'grade': student.grade,
            'teacher': str(student.teacher) if student.teacher else None,
            'photo': photo_url(request, student.photo),
        }
        for student in Student.objects.select_related('teacher')
    ]
    return JsonResponse({'students': students})
