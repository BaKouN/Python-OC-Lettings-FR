"""Unit tests of the root URL configuration."""

from django.urls import resolve, reverse

from oc_lettings_site import views


def test_home_url():
    """index maps to / and the home page view."""
    assert reverse('index') == '/'
    assert resolve('/').func is views.index
