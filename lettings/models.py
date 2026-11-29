"""Data models of the lettings app."""

from django.core.validators import MaxValueValidator, MinLengthValidator
from django.db import models


class Address(models.Model):
    """Postal address of a letting, in the US format.

    Attributes:
        number: Street number, up to 9999.
        street: Street name.
        city: City name.
        state: Two-letter state code, e.g. "CA".
        zip_code: ZIP code, up to 99999.
        country_iso_code: Three-letter ISO 3166 country code, e.g. "USA".
    """
    number = models.PositiveIntegerField(validators=[MaxValueValidator(9999)])
    street = models.CharField(max_length=64)
    city = models.CharField(max_length=64)
    state = models.CharField(max_length=2, validators=[MinLengthValidator(2)])
    zip_code = models.PositiveIntegerField(validators=[MaxValueValidator(99999)])
    country_iso_code = models.CharField(max_length=3, validators=[MinLengthValidator(3)])

    class Meta:
        """Model options: the plural shown in the admin."""

        verbose_name_plural = 'addresses'

    def __str__(self):
        """Return the street line, e.g. "7217 Bedford Street"."""
        return f'{self.number} {self.street}'


class Letting(models.Model):
    """Property offered for rent.

    Attributes:
        title: Name of the letting shown on the site.
        address: Address of the property, one per letting.
    """
    title = models.CharField(max_length=256)
    address = models.OneToOneField(Address, on_delete=models.CASCADE)

    def __str__(self):
        """Return the title of the letting."""
        return self.title
