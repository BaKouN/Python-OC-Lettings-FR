"""Unit tests of the lettings URL routes."""

from django.urls import resolve, reverse

from lettings import views


def test_index_url():
    """lettings:index maps to /lettings/ and the index view."""
    assert reverse('lettings:index') == '/lettings/'
    assert resolve('/lettings/').func is views.index


def test_letting_url():
    """lettings:letting maps to /lettings/<id>/ and the letting view."""
    assert reverse('lettings:letting', kwargs={'letting_id': 1}) == '/lettings/1/'
    assert resolve('/lettings/1/').func is views.letting
