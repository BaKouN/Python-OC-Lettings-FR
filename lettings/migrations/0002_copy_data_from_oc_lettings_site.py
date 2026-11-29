from django.db import migrations


def copy_lettings(apps, schema_editor):
    """Copy addresses and lettings from oc_lettings_site, keeping their ids.

    The ids appear in the public URLs (/lettings/<id>/), so they must not change.
    """
    OldAddress = apps.get_model('oc_lettings_site', 'Address')
    OldLetting = apps.get_model('oc_lettings_site', 'Letting')
    Address = apps.get_model('lettings', 'Address')
    Letting = apps.get_model('lettings', 'Letting')

    Address.objects.bulk_create(
        Address(
            id=old.id,
            number=old.number,
            street=old.street,
            city=old.city,
            state=old.state,
            zip_code=old.zip_code,
            country_iso_code=old.country_iso_code,
        )
        for old in OldAddress.objects.all()
    )
    Letting.objects.bulk_create(
        Letting(id=old.id, title=old.title, address_id=old.address_id)
        for old in OldLetting.objects.all()
    )


def delete_lettings(apps, schema_editor):
    """Undo the copy: the original rows are still in oc_lettings_site."""
    apps.get_model('lettings', 'Letting').objects.all().delete()
    apps.get_model('lettings', 'Address').objects.all().delete()


class Migration(migrations.Migration):

    dependencies = [
        ('lettings', '0001_initial'),
        ('oc_lettings_site', '0001_initial'),
    ]

    operations = [
        migrations.RunPython(copy_lettings, delete_lettings),
    ]
