"""Set the ``admin`` account's password from the ``ADMIN_PASSWORD`` variable."""

import os

from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError

USERNAME = 'admin'


class Command(BaseCommand):
    """Replace the demo admin password, which is public, before serving."""

    help = (
        "Set the admin password from ADMIN_PASSWORD, "
        "or disable password login for admin when it is not set."
    )

    def handle(self, *args, **options):
        """Apply ADMIN_PASSWORD to the admin account.

        Raises:
            CommandError: If the admin account does not exist or the
                password fails the configured password validators.
        """
        try:
            user = get_user_model().objects.get(username=USERNAME)
        except get_user_model().DoesNotExist:
            raise CommandError(f"No user named {USERNAME!r}.")

        password = os.environ.get('ADMIN_PASSWORD', '')
        if not password:
            user.set_unusable_password()
            user.save(update_fields=['password'])
            self.stderr.write("ADMIN_PASSWORD is not set: admin login is disabled.")
            return

        try:
            validate_password(password, user)
        except ValidationError as error:
            raise CommandError(" ".join(error.messages))
        user.set_password(password)
        user.save(update_fields=['password'])
        self.stdout.write("Admin password set from ADMIN_PASSWORD.")
