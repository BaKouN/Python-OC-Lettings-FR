"""Unit tests of the profiles model."""

from profiles.models import Profile


def test_profile_str_is_username(profile):
    """A profile reads as the username of its owner."""
    assert str(profile) == 'HeadlinesGazer'


def test_profile_plural_in_admin():
    """The admin shows "profiles"."""
    assert Profile._meta.verbose_name_plural == 'profiles'
