from decimal import Decimal

from django.core.management import call_command
from django.db import IntegrityError, transaction
from django.test import override_settings
from django.urls import reverse

from accounts.models import User
from accounts.tests import BaseTestCase

from .models import Course, Enrollment, Grade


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
        self.assertEqual(self.other.grade.value, Decimal('5.0'))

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


class SeedDemoTests(BaseTestCase):
    @override_settings(DEBUG=True)
    def test_seed_can_be_repeated_and_resets_grades(self):
        User.objects.all().delete()
        call_command('seed_demo', verbosity=0)
        Grade.objects.all().delete()
        call_command('seed_demo', verbosity=0)
        self.assertEqual((User.objects.count(), Course.objects.count(), Grade.objects.count()),
                         (5, 3, 2))
