from django.contrib.auth.models import AbstractUser, UserManager as DjangoUserManager
from django.db import models


class UserManager(DjangoUserManager):
    def create_superuser(self, username, email=None, password=None, **extra_fields):
        extra_fields['role'] = User.Role.ADMIN
        return super().create_superuser(username, email, password, **extra_fields)


class User(AbstractUser):
    class Role(models.TextChoices):
        STUDENT = 'student', 'Student'
        LECTURER = 'lecturer', 'Lecturer'
        ADMIN = 'admin', 'Administrator'

    email = models.EmailField('e-mail', unique=True)
    role = models.CharField(max_length=10, choices=Role.choices, default=Role.STUDENT)
    album_number = models.CharField(
        max_length=20, unique=True, null=True, blank=True, help_text='Students only')

    objects = UserManager()

    def save(self, *args, **kwargs):
        # The role is the only source of permissions: only administrators enter /admin/.
        self.is_staff = self.is_superuser = self.role == self.Role.ADMIN
        super().save(*args, **kwargs)

    def __str__(self):
        return self.get_full_name() or self.username
