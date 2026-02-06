from django.db import models

# Create your models here.


from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    STUDENT = 'STUDENT'
    LIBRARIAN = 'LIBRARIAN'

    ROLE_CHOICES = (
        (STUDENT, 'Student'),
        (LIBRARIAN, 'Librarian'),
    )

    role = models.CharField(max_length=20, choices=ROLE_CHOICES)
    groups = models.ManyToManyField(
        "auth.Group",
        blank=True,
        related_name="custom_user_set",
        related_query_name="user",
    )

    user_permissions = models.ManyToManyField(
        "auth.Permission",
        blank=True,
        related_name="custom_user_permissions_set",
        related_query_name="user",
    )


class Author(models.Model):
    name = models.CharField(max_length=100)
    bio = models.TextField(blank=True, null=True)

class Genre(models.Model):
    name = models.CharField(max_length=50)