from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.auth.decorators import login_required, permission_required
from django.http import JsonResponse

from .models import Student


@login_required
def student_list(request):
    students = Student.objects.order_by("id")
    return JsonResponse(
        {
            "students": [
                {
                    "student_id": student.id,
                    "name": student.name,
                    "email": student.email,
                }
                for student in students
            ]
        }
    )


@login_required
def student_detail(request, student_id):
    try:
        student = Student.objects.get(pk=student_id)
    except Student.DoesNotExist:
        return JsonResponse({"error": "Student not found"}, status=404)

    return JsonResponse(
        {
            "student_id": student.id,
            "name": student.name,
            "email": student.email,
        }
    )


@login_required
def secure_data_view(request):
    return JsonResponse(
        {
            "message": "You are authenticated.",
            "username": request.user.username,
        }
    )


@staff_member_required
def staff_data_view(request):
    return JsonResponse({"message": "Staff access granted."})


@permission_required("students.view_student", raise_exception=True)
def student_records_view(request):
    return JsonResponse({"message": "Student record access granted."})
