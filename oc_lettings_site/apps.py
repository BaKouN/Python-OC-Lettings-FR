"""Application configuration for the main oc_lettings_site app."""

from django.apps import AppConfig


class OCLettingsSiteConfig(AppConfig):
    """Register the main app, which holds the home page and shared templates."""
    name = 'oc_lettings_site'
