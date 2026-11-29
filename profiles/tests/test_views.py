"""Integration tests of the profiles views: URL, view, database and template."""

from django.urls import reverse
from pytest_django.asserts import assertContains, assertTemplateUsed


def test_index_lists_profiles(client, profile):
    """The list page shows each username with a link to its profile."""
    response = client.get(reverse('profiles:index'))

    assert response.status_code == 200
    assertTemplateUsed(response, 'profiles/index.html')
    assertContains(response, reverse('profiles:profile', kwargs={'username': 'HeadlinesGazer'}))


def test_profile_shows_user_details(client, profile):
    """The detail page shows the user's names, email and favorite city."""
    response = client.get(reverse('profiles:profile', kwargs={'username': 'HeadlinesGazer'}))

    assert response.status_code == 200
    assertTemplateUsed(response, 'profiles/profile.html')
    for text in ('Jamie', 'Lal', 'jssssss33@acee9.live', 'Buenos Aires'):
        assertContains(response, text)


def test_unknown_profile_returns_404(client, db, caplog):
    """A username that matches no profile gives a logged 404, not a server error."""
    response = client.get(reverse('profiles:profile', kwargs={'username': 'nobody'}))

    assert response.status_code == 404
    assert 'Profile not found: username=nobody' in caplog.text
