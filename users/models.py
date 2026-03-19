from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    college = models.CharField(max_length=200, blank=True)
    phone = models.CharField(max_length=15, blank=True)
    bio = models.TextField(blank=True)
    profile_pic = models.ImageField(upload_to='profiles/', blank=True, null=True)

    def __str__(self):
        return self.username
