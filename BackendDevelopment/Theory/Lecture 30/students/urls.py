from django.urls import path

from . import views

urlpatterns = [
    path("students/", views.student_list, name="student-list"),
    path(
        "students/<int:student_id>/",
        views.student_detail,
        name="student-detail",
    ),
    path("secure-data/", views.secure_data_view, name="secure-data"),
    path("staff-data/", views.staff_data_view, name="staff-data"),
    path("student-records/", views.student_records_view, name="student-records"),
]
