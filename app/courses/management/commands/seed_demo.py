from decimal import Decimal

from django.conf import settings
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction

from accounts.models import User
from courses.models import Course, Enrollment, Grade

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
        self.stdout.write(self.style.SUCCESS('Demo data ready.'))
