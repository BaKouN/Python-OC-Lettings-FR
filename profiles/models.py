"""Data models of the profiles app."""

from django.contrib.auth.models import User
from django.db import models


class Profile(models.Model):
    """Extra information about a site user.

    Attributes:
        user: Django user account the profile belongs to, one profile per user.
        favorite_city: City the user prefers, optional.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    favorite_city = models.CharField(max_length=64, blank=True)

    def __str__(self):
        """Return the username of the profile owner."""
        return self.user.username
