"""Tests of the settings read from the environment."""

import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_log_level_accepts_lowercase():
    """LOG_LEVEL=debug starts the site like LOG_LEVEL=DEBUG."""
    env = {**os.environ, 'SECRET_KEY': 'test-only', 'SENTRY_DSN': '', 'LOG_LEVEL': 'debug'}

    result = subprocess.run(
        [sys.executable, 'manage.py', 'check'],
        cwd=ROOT, env=env, capture_output=True, text=True, timeout=60,
    )

    assert result.returncode == 0, result.stderr
