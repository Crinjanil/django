from django.shortcuts import render, redirect, get_object_or_404
from .models import Application
from .forms import ApplicationForm, ReviewForm
from django.contrib.auth.decorators import login_required


@login_required
def my_courses(request):
    applications = Application.objects.filter(user=request.user)
    return render(request, "orders/my_courses.html", {"applications": applications})


@login_required
def create_courses(request):
    if request.method == "POST":
        form = ApplicationForm(request.POST)
        if form.is_valid():
            application = form.save(commit=False)
            application.user = request.user
            application.save()
            return redirect("my_courses")
    else:
        form = ApplicationForm()
    return render(request, "orders/create_course.html", {"form": form})


@login_required
def create_review(request, application_id):
    application = get_object_or_404(Application, id=application_id, user=request.user)
    if application.status != "completed":
        return redirect("my_courses")
    if hasattr(application, "review"):
        return redirect("my_courses")
    if request.method == "POST":
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.application = application
            review.save()
            return redirect("my_courses")
    else:
        form = ReviewForm()
    return render(
        request, "orders/create_review.html", {"form": form, "application": application}
    )
