from datetime import date, timedelta

from django.contrib import messages
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from accounts.models import User
from accounts.views import role_required

from .forms import GradesForm
from .models import ClassSession, Course, Enrollment


@role_required(User.Role.STUDENT)
def my_grades(request):
    enrollments = (Enrollment.objects.filter(student=request.user)
                   .select_related('course__lecturer', 'grade').order_by('course__name'))
    return render(request, 'my_grades.html', {'enrollments': enrollments})


@role_required(User.Role.LECTURER)
def course_grades(request, course_id):
    course = get_object_or_404(Course, pk=course_id)
    if course.lecturer != request.user:  # BR-03
        raise PermissionDenied
    enrollments = (course.enrollments.select_related('student', 'grade')
                   .order_by('student__last_name', 'student__first_name'))
    form = GradesForm(enrollments, request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Grades saved.')
        return redirect('course_grades', course_id=course.pk)
    return render(request, 'course_grades.html', {'course': course, 'form': form})


@role_required(User.Role.STUDENT)
def timetable(request):
    """Classes of one week, Monday to Sunday. ?week= is any date in that week."""
    today = timezone.localdate()
    try:
        day = date.fromisoformat(request.GET['week'])
        if not 2000 <= day.year <= 2100:
            raise ValueError
    except (KeyError, ValueError):
        day = today
    monday = day - timedelta(days=day.weekday())
    week = timedelta(days=7)
    sessions = (ClassSession.objects
                .filter(course__enrollments__student=request.user,
                        date__gte=monday, date__lt=monday + week)
                .select_related('course__lecturer'))
    return render(request, 'timetable.html', {
        'sessions': sessions, 'monday': monday, 'sunday': monday + timedelta(days=6),
        'previous_week': monday - week, 'next_week': monday + week,
        'is_current_week': monday <= today < monday + week})
