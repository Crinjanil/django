from django.urls import path
from orders import views

urlpatterns = [
    path("", views.my_courses, name="my_courses"),
    path("create/", views.create_courses, name="create_course"),
    path("<int:application_id>/review/", views.create_review, name="create_review"),
]
