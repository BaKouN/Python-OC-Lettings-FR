"""Register the lettings models in the Django admin."""

from django.contrib import admin

from .models import Address, Letting


admin.site.register(Letting)
admin.site.register(Address)
