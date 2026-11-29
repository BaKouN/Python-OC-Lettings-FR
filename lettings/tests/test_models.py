"""Unit tests of the lettings models."""

from lettings.models import Address, Letting


def test_address_str_is_number_and_street(address):
    """An address reads as its street line."""
    assert str(address) == '7217 Bedford Street'


def test_letting_str_is_title(letting):
    """A letting reads as its title."""
    assert str(letting) == 'Joshua Tree Green Haus'


def test_address_plural_in_admin():
    """The admin shows "addresses", not Django's default "addresss"."""
    assert Address._meta.verbose_name_plural == 'addresses'


def test_letting_plural_in_admin():
    """The admin shows "lettings"."""
    assert Letting._meta.verbose_name_plural == 'lettings'
