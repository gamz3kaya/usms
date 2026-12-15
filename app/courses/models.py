from django.conf import settings
from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=150)
    ects = models.PositiveSmallIntegerField('ECTS', default=3)
    capacity = models.PositiveIntegerField(default=30)
    lecturer = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='taught_courses',
        limit_choices_to={'role': 'lecturer'})

    class Meta:
        ordering = ['name']

    def __str__(self):
        return self.name


class Enrollment(models.Model):
    student = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='enrollments',
        limit_choices_to={'role': 'student'})
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    enrolled_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['student', 'course'], name='one_enrollment_per_course'),
        ]

    def __str__(self):
        return f'{self.student} - {self.course}'
