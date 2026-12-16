from datetime import time, timedelta
from decimal import Decimal

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from accounts.models import User
from courses.models import ClassSession, Course, Enrollment, Grade

# Invented people, for the local demo only.
DEMO_PASSWORD = 'usms-demo-2026'
PEOPLE = [
    ('admin', 'Maria', 'Zielinska', User.Role.ADMIN, None),
    ('nowak', 'Jan', 'Nowak', User.Role.LECTURER, None),
    ('wozniak', 'Ewa', 'Wozniak', User.Role.LECTURER, None),
    ('ana', 'Ana', 'Silva', User.Role.STUDENT, '100001'),
    ('piotr', 'Piotr', 'Kowalski', User.Role.STUDENT, '100002'),
]
COURSES = [
    ('Databases', 5, 'nowak', ['ana', 'piotr']),
    ('Web Development', 4, 'nowak', ['ana']),
    ('Statistics', 3, 'wozniak', ['piotr']),
]
GRADES = {('Web Development', 'ana'): Decimal('4.5'), ('Statistics', 'piotr'): Decimal('3.5')}
# Course, weekday (0 = Monday), start, end, room
CLASSES = [
    ('Databases', 0, time(9, 15), time(10, 45), 'B-12'),
    ('Databases', 2, time(11, 0), time(12, 30), 'Lab 3'),
    ('Web Development', 3, time(13, 15), time(14, 45), 'Lab 1'),
    ('Statistics', 1, time(9, 15), time(10, 45), 'A-204'),
]
WEEKS = 8  # the timetable starts in the week in which the command is run


class Command(BaseCommand):
    help = 'Create or reset demo users and courses (local demo only).'

    @transaction.atomic
    def handle(self, *args, **options):
        if not settings.DEBUG:
            raise CommandError('Demo data is only allowed when DEBUG is on.')
        users = {}
        for username, first, last, role, album in PEOPLE:
            user, _ = User.objects.update_or_create(username=username, defaults={
                'first_name': first, 'last_name': last, 'role': role, 'album_number': album,
                'email': f'{username}@usms.example', 'is_active': True})
            user.set_password(DEMO_PASSWORD)
            user.save()
            users[username] = user
        for name, ects, lecturer, students in COURSES:
            course, _ = Course.objects.update_or_create(
                name=name, defaults={'ects': ects, 'lecturer': users[lecturer]})
            for student in students:
                enrollment, _ = Enrollment.objects.get_or_create(
                    course=course, student=users[student])
                # Databases stays ungraded, so the demo can show a lecturer entering a grade.
                Grade.objects.filter(enrollment=enrollment).delete()
                if (name, student) in GRADES:
                    Grade.objects.create(enrollment=enrollment, value=GRADES[name, student])
        today = timezone.localdate()
        monday = today - timedelta(days=today.weekday())
        ClassSession.objects.filter(course__name__in=[c[0] for c in COURSES]).delete()
        for name, weekday, start, end, room in CLASSES:
            course = Course.objects.get(name=name)
            ClassSession.objects.bulk_create(
                ClassSession(course=course, date=monday + timedelta(days=weekday, weeks=week),
                             start_time=start, end_time=end, room=room)
                for week in range(WEEKS))
        self.stdout.write(self.style.SUCCESS('Demo data ready.'))
