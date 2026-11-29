from django.db import migrations


def copy_profiles(apps, schema_editor):
    """Copy profiles from oc_lettings_site, keeping their ids and users."""
    OldProfile = apps.get_model('oc_lettings_site', 'Profile')
    Profile = apps.get_model('profiles', 'Profile')

    Profile.objects.bulk_create(
        Profile(id=old.id, user_id=old.user_id, favorite_city=old.favorite_city)
        for old in OldProfile.objects.all()
    )


def delete_profiles(apps, schema_editor):
    """Undo the copy: the original rows are still in oc_lettings_site."""
    apps.get_model('profiles', 'Profile').objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ('profiles', '0001_initial'),
        ('oc_lettings_site', '0002_drop_profile_reverse_accessor'),
    ]

    operations = [
        migrations.RunPython(copy_profiles, delete_profiles),
    ]
