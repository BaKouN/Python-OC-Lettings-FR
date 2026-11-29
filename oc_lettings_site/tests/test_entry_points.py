"""Smoke tests of the server entry points used in production."""

from oc_lettings_site import asgi, wsgi


def test_wsgi_application_loads():
    """Gunicorn can import a callable WSGI application."""
    assert callable(wsgi.application)


def test_asgi_application_loads():
    """An ASGI server can import a callable application."""
    assert callable(asgi.application)
