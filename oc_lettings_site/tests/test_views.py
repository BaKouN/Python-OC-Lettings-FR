"""Integration tests of the home page and the custom error pages."""

from django.test import RequestFactory
from django.urls import reverse
from django.views.defaults import server_error
from pytest_django.asserts import assertContains, assertTemplateUsed


def test_home_page_links_to_both_sections(client):
    """The home page links to the lettings and profiles lists."""
    response = client.get(reverse('index'))

    assert response.status_code == 200
    assertTemplateUsed(response, 'index.html')
    assertContains(response, 'Welcome to Orange County Lettings')
    assertContains(response, reverse('lettings:index'))
    assertContains(response, reverse('profiles:index'))


def test_unknown_url_renders_custom_404(client, settings):
    """With DEBUG off, a missing page renders 404.html inside the site layout."""
    settings.DEBUG = False

    response = client.get('/this-page-does-not-exist/')

    assert response.status_code == 404
    assertTemplateUsed(response, '404.html')
    assertTemplateUsed(response, 'base.html')
    assertContains(response, 'Page not found', status_code=404)


def test_server_error_renders_standalone_500():
    """The 500 page renders without the layout, so it cannot fail with it."""
    response = server_error(RequestFactory().get('/'))

    assert response.status_code == 500
    assert b'Something went wrong' in response.content
    assert b'stylesheet' not in response.content
