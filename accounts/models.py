from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    roll_no = models.CharField(max_length=20, unique=True, null=True, blank=True)
    department = models.CharField(max_length=50, null=True, blank=True)
    mailid = models.EmailField(unique=True, null=True, blank=True)

    def __str__(self):
        return self.username

class Book(models.Model):
    title = models.CharField(max_length=100)
    author = models.CharField(max_length=100)
    description = models.TextField()
    published_date = models.DateField()

    def __str__(self):
        return self.title
