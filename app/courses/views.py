from django.contrib import messages
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render

from accounts.models import User
from accounts.views import role_required

from .forms import GradesForm
from .models import Course, Enrollment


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
