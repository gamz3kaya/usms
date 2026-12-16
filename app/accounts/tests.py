from django.test import TestCase
from django.urls import reverse

from courses.models import Course, Enrollment

from .models import User

PASSWORD = 'test-pass-4821'


class BaseTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.admin = User.objects.create_superuser('boss', 'boss@usms.example', PASSWORD)
        cls.student = cls.make_user('ana', User.Role.STUDENT)
        cls.lecturer = cls.make_user('nowak', User.Role.LECTURER)

    @staticmethod
    def make_user(name, role):
        return User.objects.create_user(name, f'{name}@usms.example', PASSWORD, role=role)

    def log_in(self, username, password=PASSWORD):
        return self.client.post(reverse('login'), {'username': username, 'password': password})


class LoginTests(BaseTestCase):
    """US01 - secure login (TC01, TC02, TC08)."""

    def test_each_role_lands_on_its_own_page(self):
        for username, page in [('ana', 'student_dashboard'), ('nowak', 'lecturer_dashboard'),
                               ('boss', 'admin:index')]:
            with self.subTest(username):
                self.log_in(username)
                response = self.client.get(reverse('home'), follow=True)
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.request['PATH_INFO'], reverse(page))
                self.client.logout()

    def test_wrong_password_shows_error_and_creates_no_session(self):
        response = self.log_in('ana', 'wrong')
        self.assertContains(response, 'Invalid username or password')
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_other_roles_get_403(self):
        for username, page in [('ana', 'admin:index'), ('ana', 'lecturer_dashboard'),
                               ('nowak', 'admin:index'), ('nowak', 'student_dashboard')]:
            with self.subTest(username=username, page=page):
                self.log_in(username)
                response = self.client.get(reverse(page), follow=True)
                self.assertContains(response, 'Access denied', status_code=403)

    def test_visitor_is_sent_to_login(self):
        for page in ['home', 'student_dashboard', 'lecturer_dashboard', 'admin:index']:
            with self.subTest(page):
                response = self.client.get(reverse(page), follow=True)
                self.assertEqual(response.request['PATH_INFO'], reverse('login'))

    def test_logout_ends_session(self):
        self.log_in('ana')
        self.client.post(reverse('logout'))
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_password_is_stored_as_hash(self):
        self.assertTrue(self.student.password.startswith('pbkdf2_'))


class ManageAccountsTests(BaseTestCase):
    """US07 - manage accounts (TC07)."""

    def add_user(self, **changes):
        data = {'username': 'piotr', 'first_name': 'Piotr', 'last_name': 'Kowalski',
                'email': 'piotr@usms.example', 'role': 'student', 'album_number': '',
                'password1': PASSWORD, 'password2': PASSWORD, 'usable_password': 'true', **changes}
        return self.client.post(reverse('admin:accounts_user_add'), data)

    def test_admin_creates_account_and_user_can_log_in(self):
        self.log_in('boss')
        self.add_user()
        self.client.logout()
        self.assertRedirects(self.log_in('piotr'), reverse('home'), target_status_code=302)

    def test_duplicate_email_is_refused(self):
        self.log_in('boss')
        response = self.add_user(email='ana@usms.example')
        self.assertContains(response, 'already exists')
        self.assertFalse(User.objects.filter(username='piotr').exists())

    def test_deactivated_user_cannot_log_in(self):
        self.student.is_active = False
        self.student.save()
        self.log_in('ana')
        self.assertNotIn('_auth_user_id', self.client.session)

    def test_losing_admin_role_removes_admin_rights(self):
        self.admin.role = User.Role.LECTURER
        self.admin.save()
        self.assertFalse(self.admin.is_staff or self.admin.is_superuser)


class ManageCoursesTests(BaseTestCase):
    """US08 - manage courses."""

    def course_data(self, **changes):
        return {'name': 'Databases', 'ects': 5, 'capacity': 30, 'lecturer': self.lecturer.pk,
                'enrollments-TOTAL_FORMS': 0, 'enrollments-INITIAL_FORMS': 0,
                'sessions-TOTAL_FORMS': 0, 'sessions-INITIAL_FORMS': 0, **changes}

    def test_admin_creates_course(self):
        self.log_in('boss')
        self.client.post(reverse('admin:courses_course_add'), self.course_data())
        self.assertEqual(Course.objects.get().lecturer, self.lecturer)

    def test_student_cannot_be_the_lecturer(self):
        self.log_in('boss')
        self.client.post(reverse('admin:courses_course_add'),
                         self.course_data(lecturer=self.student.pk))
        self.assertFalse(Course.objects.exists())

    def test_renamed_course_is_visible_to_student_and_lecturer(self):
        course = Course.objects.create(name='Old name', lecturer=self.lecturer)
        Enrollment.objects.create(course=course, student=self.student)
        self.log_in('boss')
        self.client.post(reverse('admin:courses_course_change', args=[course.pk]),
                         self.course_data(name='New name'))
        for username in ['ana', 'nowak']:
            self.client.logout()
            self.log_in(username)
            self.assertContains(self.client.get(reverse('home'), follow=True), 'New name')

    def test_student_sees_only_own_courses(self):
        Course.objects.create(name='Secret course', lecturer=self.lecturer)
        self.log_in('ana')
        self.assertNotContains(self.client.get(reverse('student_dashboard')), 'Secret course')
