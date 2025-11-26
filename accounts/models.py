
from django.db import models
from django.contrib.auth.models import User

class Profile(models.Model):
    ROLE_CHOICES = (
        ('user', 'User'),
        ('centerowner', 'Center Owner'),
    )

    CENTER_CHOICES = (
        ('balasore', 'Balasore Center'),
        ('bbsr', 'BBSR Center'),
        ('basta', 'Basta Center'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')
    center = models.CharField(max_length=20, choices=CENTER_CHOICES, default='balasore')

    def __str__(self):
        return f"{self.user.username} - {self.role} - {self.center}"
