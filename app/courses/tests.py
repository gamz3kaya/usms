from datetime import date, time, timedelta
from decimal import Decimal

from django.core.management import call_command
from django.db import IntegrityError, transaction
from django.test import override_settings
from django.urls import reverse
from django.utils import timezone

from accounts.models import User
from accounts.tests import BaseTestCase

from .models import ClassSession, Course, Enrollment, Grade


class GradeTests(BaseTestCase):
    """US02 and US05 - view and enter grades (TC03, TC05, TC06, TC09)."""

    @classmethod
    def setUpTestData(cls):
        super().setUpTestData()
        cls.other_student = cls.make_user('piotr', User.Role.STUDENT)
        cls.other_lecturer = cls.make_user('wozniak', User.Role.LECTURER)
        cls.course = Course.objects.create(name='Databases', lecturer=cls.lecturer)
        cls.mine = Enrollment.objects.create(course=cls.course, student=cls.student)
        cls.other = Enrollment.objects.create(course=cls.course, student=cls.other_student)
        cls.url = reverse('course_grades', args=[cls.course.pk])

    def enter(self, mine='', other=''):
        return self.client.post(self.url, {
            f'grade_{self.mine.pk}': mine, f'grade_{self.other.pk}': other}, follow=True)

    def test_lecturer_enters_grade_and_student_sees_it(self):
        self.log_in('nowak')
        self.assertContains(self.enter(mine='4.5'), 'Grades saved.')
        self.client.logout()
        self.log_in('ana')
        self.assertContains(self.client.get(reverse('my_grades')), '<td>4.5</td>', html=True)

    def test_grade_outside_scale_saves_nothing(self):
        self.log_in('nowak')
        response = self.enter(mine='4.2', other='5.0')
        self.assertContains(response, 'Choose a grade from the scale')
        self.assertFalse(Grade.objects.exists())

    def test_database_refuses_grade_outside_scale(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Grade.objects.create(enrollment=self.mine, value=Decimal('4.2'))

    def test_grade_can_be_corrected_and_cleared(self):
        self.log_in('nowak')
        self.enter(mine='3.0')
        self.enter(mine='4.0')
        self.assertEqual(Grade.objects.get().value, Decimal('4.0'))
        self.enter(mine='')
        self.assertFalse(Grade.objects.exists())

    def test_student_missing_from_the_submitted_page_keeps_grade(self):
        Grade.objects.create(enrollment=self.other, value=Decimal('5.0'))
        self.log_in('nowak')
        self.client.post(self.url, {f'grade_{self.mine.pk}': '3.5'})
        # Read from the database: self.other still remembers the grade created above.
        self.assertEqual(Grade.objects.get(enrollment=self.other).value, Decimal('5.0'))

    def test_only_the_course_lecturer_can_open_or_save_grades(self):
        for username in ['wozniak', 'ana', 'boss']:
            with self.subTest(username):
                self.log_in(username)
                self.assertEqual(self.client.get(self.url).status_code, 403)
                self.assertEqual(self.enter(mine='5.0').status_code, 403)
        self.assertFalse(Grade.objects.exists())

    def test_student_sees_only_own_grades(self):
        Grade.objects.create(enrollment=self.other, value=Decimal('3.5'))
        self.log_in('ana')
        response = self.client.get(reverse('my_grades'))
        self.assertNotContains(response, '3.5')
        self.assertContains(response, '&mdash;')


class TimetableTests(BaseTestCase):
    """US03 - view timetable (TC04)."""

    @classmethod
    def setUpTestData(cls):
        super().setUpTestData()
        cls.url = reverse('timetable')
        cls.course = Course.objects.create(name='Databases', lecturer=cls.lecturer)
        Enrollment.objects.create(course=cls.course, student=cls.student)

    @staticmethod
    def add_class(course, day, room):
        return ClassSession.objects.create(
            course=course, date=day, start_time=time(9, 15), end_time=time(10, 45), room=room)

    def rooms(self, **query):
        return [s.room for s in self.client.get(self.url, query).context['sessions']]

    def test_current_week_is_shown_with_all_details(self):
        today = timezone.localdate()
        self.add_class(self.course, today, 'B-12')
        self.add_class(self.course, today + timedelta(days=7), 'Next')
        self.log_in('ana')
        response = self.client.get(self.url)
        for text in ['Databases', 'B-12', '09:15 - 10:45', today.strftime('%A'), 'nowak']:
            self.assertContains(response, text)
        self.assertNotContains(response, 'Next</td>')

    def test_week_runs_from_monday_to_sunday(self):
        for day, room in [(3, 'before'), (4, 'monday'), (10, 'sunday'), (11, 'after')]:
            self.add_class(self.course, date(2027, 1, day), room)
        self.log_in('ana')
        self.assertEqual(self.rooms(week='2027-01-07'), ['monday', 'sunday'])
        self.assertEqual(self.rooms(week='2027-01-11'), ['after'])

    def test_next_week_link(self):
        self.log_in('ana')
        self.assertContains(self.client.get(self.url, {'week': '2026-12-30'}),
                            'href="?week=2027-01-04"')

    def test_wrong_week_value_shows_current_week(self):
        self.add_class(self.course, timezone.localdate(), 'now')
        self.log_in('ana')
        for value in ['abc', '', '2027-02-30', '9999-12-31', '0001-01-01']:
            with self.subTest(value):
                self.assertEqual(self.rooms(week=value), ['now'])

    def test_other_courses_are_hidden(self):
        other = Course.objects.create(name='Statistics', lecturer=self.lecturer)
        self.add_class(other, timezone.localdate(), 'A-204')
        self.log_in('ana')
        self.assertContains(self.client.get(self.url), 'No classes this week.')

    def test_only_students_open_it(self):
        self.log_in('nowak')
        self.assertEqual(self.client.get(self.url).status_code, 403)

    def test_admin_cannot_save_class_that_ends_before_it_starts(self):
        self.log_in('boss')
        data = {'name': 'Databases', 'ects': 5, 'capacity': 30, 'lecturer': self.lecturer.pk,
                'enrollments-TOTAL_FORMS': 0, 'enrollments-INITIAL_FORMS': 0,
                'sessions-TOTAL_FORMS': 1, 'sessions-INITIAL_FORMS': 0,
                'sessions-0-course': self.course.pk, 'sessions-0-date': '2027-01-04',
                'sessions-0-start_time': '10:00', 'sessions-0-end_time': '09:00',
                'sessions-0-room': 'B-12'}
        url = reverse('admin:courses_course_change', args=[self.course.pk])
        self.assertContains(self.client.post(url, data), 'must be later than the start time')
        self.client.post(url, {**data, 'sessions-0-end_time': '11:00'})
        self.assertEqual(ClassSession.objects.count(), 1)


class SeedDemoTests(BaseTestCase):
    @override_settings(DEBUG=True)
    def test_seed_can_be_repeated_and_resets_grades(self):
        User.objects.all().delete()
        call_command('seed_demo', verbosity=0)
        Grade.objects.all().delete()
        call_command('seed_demo', verbosity=0)
        self.assertEqual((User.objects.count(), Course.objects.count(), Grade.objects.count(),
                          ClassSession.objects.count()), (5, 3, 2, 32))
