from django.contrib import admin
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import path

from accounts import views
from accounts.forms import LoginForm
from courses.views import course_grades, my_grades, timetable

urlpatterns = [
    path('', views.home, name='home'),
    path('login/', LoginView.as_view(
        authentication_form=LoginForm, redirect_authenticated_user=False), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('student/', views.student_dashboard, name='student_dashboard'),
    path('student/grades/', my_grades, name='my_grades'),
    path('student/timetable/', timetable, name='timetable'),
    path('lecturer/', views.lecturer_dashboard, name='lecturer_dashboard'),
    path('lecturer/courses/<int:course_id>/grades/', course_grades, name='course_grades'),
    path('admin/', admin.site.urls),
]
