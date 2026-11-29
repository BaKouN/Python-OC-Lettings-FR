"""Tests of the set_admin_password management command."""

import pytest
from django.contrib.auth.models import User
from django.core.management import CommandError, call_command

DEMO_PASSWORD = 'Abc1234!'


@pytest.fixture
def admin(db):
    """The admin account as shipped in the demo database."""
    return User.objects.create_superuser('admin', password=DEMO_PASSWORD)


def test_sets_the_password_from_the_environment(admin, monkeypatch):
    """The new password works and the public demo one no longer does."""
    monkeypatch.setenv('ADMIN_PASSWORD', 'a-long-production-secret')

    call_command('set_admin_password')

    admin.refresh_from_db()
    assert admin.check_password('a-long-production-secret')
    assert not admin.check_password(DEMO_PASSWORD)


def test_disables_password_login_when_unset(admin, monkeypatch):
    """Without ADMIN_PASSWORD, nobody can log in as admin with a password."""
    monkeypatch.delenv('ADMIN_PASSWORD', raising=False)

    call_command('set_admin_password')

    admin.refresh_from_db()
    assert not admin.has_usable_password()


def test_rejects_a_weak_password(admin, monkeypatch):
    """The password validators apply, and the old password is kept."""
    monkeypatch.setenv('ADMIN_PASSWORD', '1234')

    with pytest.raises(CommandError):
        call_command('set_admin_password')

    admin.refresh_from_db()
    assert admin.check_password(DEMO_PASSWORD)


def test_fails_without_an_admin_account(db, monkeypatch):
    """A missing admin account is an error, not a silent no-op."""
    monkeypatch.setenv('ADMIN_PASSWORD', 'a-long-production-secret')

    with pytest.raises(CommandError):
        call_command('set_admin_password')
