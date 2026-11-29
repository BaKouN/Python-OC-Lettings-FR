"""Fixtures shared by the profiles tests."""

import pytest
from django.contrib.auth.models import User

from profiles.models import Profile


@pytest.fixture
def profile(db):
    """Create and return a user with a profile in the test database."""
    user = User.objects.create_user(
        username='HeadlinesGazer',
        first_name='Jamie',
        last_name='Lal',
        email='jssssss33@acee9.live',
    )
    return Profile.objects.create(user=user, favorite_city='Buenos Aires')
