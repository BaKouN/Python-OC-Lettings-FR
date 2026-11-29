from django.db import migrations

MOVED_MODELS = {
    'address': 'lettings',
    'letting': 'lettings',
    'profile': 'profiles',
}


def repoint_admin_history(apps, schema_editor):
    """Point admin log entries at the new models, then drop the old content types.

    The copies kept every id, so each entry still designates the same object
    and stays clickable in the admin. Deleting the old content types also
    deletes their permissions, which no user or group holds.
    """
    ContentType = apps.get_model('contenttypes', 'ContentType')
    LogEntry = apps.get_model('admin', 'LogEntry')
    for model, new_app in MOVED_MODELS.items():
        old = ContentType.objects.filter(app_label='oc_lettings_site', model=model).first()
        if old is None:
            continue
        new, _ = ContentType.objects.get_or_create(app_label=new_app, model=model)
        LogEntry.objects.filter(content_type=old).update(content_type=new)
        old.delete()


def restore_admin_history(apps, schema_editor):
    """Point admin log entries back at the oc_lettings_site models."""
    ContentType = apps.get_model('contenttypes', 'ContentType')
    LogEntry = apps.get_model('admin', 'LogEntry')
    for model, new_app in MOVED_MODELS.items():
        new = ContentType.objects.filter(app_label=new_app, model=model).first()
        if new is None:
            continue
        old, _ = ContentType.objects.get_or_create(app_label='oc_lettings_site', model=model)
        LogEntry.objects.filter(content_type=new).update(content_type=old)


class Migration(migrations.Migration):

    dependencies = [
        ('oc_lettings_site', '0002_drop_profile_reverse_accessor'),
        ('lettings', '0002_copy_data_from_oc_lettings_site'),
        ('profiles', '0002_copy_data_from_oc_lettings_site'),
        ('admin', '0003_logentry_add_action_flag_choices'),
        ('contenttypes', '0002_remove_content_type_name'),
    ]

    operations = [
        migrations.RunPython(repoint_admin_history, restore_admin_history),
        migrations.RemoveField(
            model_name='letting',
            name='address',
        ),
        migrations.RemoveField(
            model_name='profile',
            name='user',
        ),
        migrations.DeleteModel(
            name='Address',
        ),
        migrations.DeleteModel(
            name='Letting',
        ),
        migrations.DeleteModel(
            name='Profile',
        ),
    ]
