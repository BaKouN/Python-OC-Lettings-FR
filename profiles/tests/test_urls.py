"""Unit tests of the profiles URL routes."""

from django.urls import resolve, reverse

from profiles import views


def test_index_url():
    """profiles:index maps to /profiles/ and the index view."""
    assert reverse('profiles:index') == '/profiles/'
    assert resolve('/profiles/').func is views.index


def test_profile_url():
    """profiles:profile maps to /profiles/<username>/ and the profile view."""
    assert reverse('profiles:profile', kwargs={'username': 'DavWin'}) == '/profiles/DavWin/'
    assert resolve('/profiles/DavWin/').func is views.profile
