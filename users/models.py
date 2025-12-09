from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

# users/models.py
class User(AbstractUser):
    avatar = models.URLField(null=True, blank=True)

