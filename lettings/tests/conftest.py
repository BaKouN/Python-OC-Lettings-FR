"""Fixtures shared by the lettings tests."""

import pytest

from lettings.models import Address, Letting


@pytest.fixture
def address(db):
    """Create and return an address in the test database."""
    return Address.objects.create(
        number=7217,
        street='Bedford Street',
        city='Brunswick',
        state='GA',
        zip_code=31525,
        country_iso_code='USA',
    )


@pytest.fixture
def letting(address):
    """Create and return a letting at the address fixture."""
    return Letting.objects.create(title='Joshua Tree Green Haus', address=address)
