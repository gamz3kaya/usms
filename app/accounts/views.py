from functools import wraps

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db.models import Count
from django.shortcuts import redirect, render

from courses.models import Course

from .models import User


def role_required(role):
    """Allow only logged-in users with the given role; everyone else gets HTTP 403."""
    def decorator(view):
        @login_required
        @wraps(view)
        def wrapper(request, *args, **kwargs):
            if request.user.role != role:
                raise PermissionDenied
            return view(request, *args, **kwargs)
        return wrapper
    return decorator


@login_required
def home(request):
    """Send each user to the start page of their role."""
    return redirect({
        User.Role.STUDENT: 'student_dashboard',
        User.Role.LECTURER: 'lecturer_dashboard',
        User.Role.ADMIN: 'admin:index',
    }[request.user.role])


@role_required(User.Role.STUDENT)
def student_dashboard(request):
    courses = Course.objects.filter(enrollments__student=request.user).select_related('lecturer')
    return render(request, 'student_dashboard.html', {'courses': courses})


@role_required(User.Role.LECTURER)
def lecturer_dashboard(request):
    courses = Course.objects.filter(lecturer=request.user).annotate(
        student_count=Count('enrollments'))
    return render(request, 'lecturer_dashboard.html', {'courses': courses})
