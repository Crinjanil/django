from django.contrib import admin
from .models import Course, Application, Review


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ["name"]


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ["user", "course", "status", "created_at"]
    list_filter = ["status"]
    actions = ["mark_as_completed"]

    def mark_as_completed(self, request, queryset):
        queryset.update(status="completed")

    mark_as_completed.short_description = "Отметить как завершенные"


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ["application", "rating", "created_at"]
    list_filter = ["rating"]
