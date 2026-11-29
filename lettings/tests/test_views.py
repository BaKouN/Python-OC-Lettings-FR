"""Integration tests of the lettings views: URL, view, database and template."""

from django.urls import reverse
from pytest_django.asserts import assertContains, assertTemplateUsed


def test_index_lists_lettings(client, letting):
    """The list page shows each letting with a link to its detail page."""
    response = client.get(reverse('lettings:index'))

    assert response.status_code == 200
    assertTemplateUsed(response, 'lettings/index.html')
    assertContains(response, 'Joshua Tree Green Haus')
    assertContains(response, reverse('lettings:letting', kwargs={'letting_id': letting.id}))


def test_letting_shows_title_and_address(client, letting):
    """The detail page shows the title and the full address."""
    response = client.get(reverse('lettings:letting', kwargs={'letting_id': letting.id}))

    assert response.status_code == 200
    assertTemplateUsed(response, 'lettings/letting.html')
    assertContains(response, 'Joshua Tree Green Haus')
    assertContains(response, '7217 Bedford Street')
    assertContains(response, 'Brunswick, GA 31525')


def test_unknown_letting_returns_404(client, db, caplog):
    """An id that matches no letting gives a logged 404, not a server error."""
    response = client.get(reverse('lettings:letting', kwargs={'letting_id': 999}))

    assert response.status_code == 404
    assert 'Letting not found: letting_id=999' in caplog.text
