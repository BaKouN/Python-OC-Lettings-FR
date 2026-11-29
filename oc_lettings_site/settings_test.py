"""Settings for the test suite: the production settings with test-only values.

The test run never reads .env, so it gets a throwaway SECRET_KEY here.
Static files are served as in development: plain storage instead of the
collectstatic manifest, and WhiteNoise reading the source folders.
"""

import os

os.environ.setdefault('SECRET_KEY', 'test-only-not-secret')

from oc_lettings_site.settings import *  # noqa: E402,F401,F403

STORAGES = {
    'default': {'BACKEND': 'django.core.files.storage.FileSystemStorage'},
    'staticfiles': {'BACKEND': 'django.contrib.staticfiles.storage.StaticFilesStorage'},
}
WHITENOISE_AUTOREFRESH = True
