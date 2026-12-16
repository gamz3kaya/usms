from decimal import Decimal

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


class Grade(models.Model):
    """Final grade of one student in one course. It needs an enrolment (BR-02)."""

    SCALE = [Decimal(v) for v in ('2.0', '3.0', '3.5', '4.0', '4.5', '5.0')]  # BR-01

    enrollment = models.OneToOneField(Enrollment, on_delete=models.PROTECT, related_name='grade')
    value = models.DecimalField(max_digits=2, decimal_places=1)
    graded_at = models.DateField(auto_now=True)

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(value__in=[
                    Decimal('2.0'), Decimal('3.0'), Decimal('3.5'),
                    Decimal('4.0'), Decimal('4.5'), Decimal('5.0')]),
                name='grade_on_polish_scale'),
        ]

    def __str__(self):
        return f'{self.enrollment}: {self.value}'


class ClassSession(models.Model):
    """One class meeting; the timetable is built from these."""

    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='sessions')
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    room = models.CharField(max_length=30)

    class Meta:
        ordering = ['date', 'start_time']
        constraints = [
            models.CheckConstraint(
                condition=models.Q(end_time__gt=models.F('start_time')),
                name='session_ends_after_start',
                violation_error_message='The end time must be later than the start time.'),
        ]

    def __str__(self):
        return f'{self.course} {self.date} {self.start_time:%H:%M}'
