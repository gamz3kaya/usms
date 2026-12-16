from django.contrib import admin

from .models import ClassSession, Course, Enrollment


class EnrollmentInline(admin.TabularInline):
    model = Enrollment
    extra = 1


class ClassSessionInline(admin.TabularInline):
    model = ClassSession
    extra = 1


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('name', 'lecturer', 'ects', 'capacity')
    search_fields = ('name',)
    inlines = [EnrollmentInline, ClassSessionInline]
