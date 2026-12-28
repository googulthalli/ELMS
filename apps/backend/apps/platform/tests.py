import os
import subprocess
import sys
from pathlib import Path
from unittest.mock import patch

from django.core.exceptions import ImproperlyConfigured
from django.test import SimpleTestCase, TestCase

from config import settings


class SettingsSafetyTests(SimpleTestCase):
    def test_local_default_is_development_only(self):
        self.assertTrue(settings.DEBUG)
        self.assertNotEqual(
            settings.SECRET_KEY, "local-only-not-a-production-secret"
        )
        self.assertTrue(settings.SECRET_KEY)

    def test_explicit_false_requires_secret_key(self):
        with patch.dict(os.environ, {"DJANGO_DEBUG": "false", "DJANGO_SECRET_KEY": ""}):
            with self.assertRaisesMessage(
                ImproperlyConfigured,
                "DJANGO_SECRET_KEY must be set when DJANGO_DEBUG is false.",
            ):
                _load_settings_in_subprocess(os.environ)

    def test_explicit_false_accepts_secret_key(self):
        with patch.dict(
            os.environ,
            {"DJANGO_DEBUG": "false", "DJANGO_SECRET_KEY": "test-only-secret"},
        ):
            loaded = _load_settings_in_subprocess(os.environ)
        self.assertFalse(loaded["DEBUG"])
        self.assertEqual(loaded["SECRET_KEY"], "test-only-secret")
        self.assertTrue(loaded["SESSION_COOKIE_SECURE"])
        self.assertTrue(loaded["CSRF_COOKIE_SECURE"])

    def test_whitespace_only_secret_key_is_rejected_outside_development(self):
        with patch.dict(
            os.environ,
            {"DJANGO_DEBUG": "false", "DJANGO_SECRET_KEY": "   "},
        ):
            with self.assertRaisesMessage(
                ImproperlyConfigured,
                "DJANGO_SECRET_KEY must be set when DJANGO_DEBUG is false.",
            ):
                _load_settings_in_subprocess(os.environ)

    def test_empty_allowed_hosts_fails_closed(self):
        with patch.dict(
            os.environ,
            {"DJANGO_DEBUG": "true", "DJANGO_ALLOWED_HOSTS": ", ,"},
        ):
            with self.assertRaisesMessage(
                ImproperlyConfigured,
                "DJANGO_ALLOWED_HOSTS must contain at least one host.",
            ):
                _load_settings_in_subprocess(os.environ)

    def test_invalid_debug_value_fails_closed(self):
        with patch.dict(
            os.environ,
            {"DJANGO_DEBUG": "ture", "DJANGO_SECRET_KEY": "test-only-secret"},
        ):
            with self.assertRaisesMessage(
                ImproperlyConfigured, "DJANGO_DEBUG must be set to a boolean value."
            ):
                _load_settings_in_subprocess(os.environ)

    def test_ssl_redirect_boolean_is_validated(self):
        with patch.dict(
            os.environ,
            {
                "DJANGO_DEBUG": "true",
                "DJANGO_SECURE_SSL_REDIRECT": "perhaps",
            },
        ):
            with self.assertRaisesMessage(
                ImproperlyConfigured,
                "DJANGO_SECURE_SSL_REDIRECT must be set to a boolean value.",
            ):
                _load_settings_in_subprocess(os.environ)

    def test_hsts_must_be_a_non_negative_integer(self):
        for value in ("abc", "-1"):
            with self.subTest(value=value), patch.dict(
                os.environ,
                {"DJANGO_DEBUG": "true", "DJANGO_SECURE_HSTS_SECONDS": value},
            ):
                with self.assertRaises(ImproperlyConfigured):
                    _load_settings_in_subprocess(os.environ)


def _load_settings_in_subprocess(overrides):
    """Import settings in a fresh interpreter to avoid module-cache leakage."""
    script = (
        "import json; from config import settings; "
        "print(json.dumps({"
        "'DEBUG': settings.DEBUG, "
        "'SECRET_KEY': settings.SECRET_KEY, "
        "'SESSION_COOKIE_SECURE': settings.SESSION_COOKIE_SECURE, "
        "'CSRF_COOKIE_SECURE': settings.CSRF_COOKIE_SECURE"
        "}))"
    )
    env = os.environ.copy()
    for name in (
        "DJANGO_DEBUG",
        "DJANGO_SECRET_KEY",
        "DJANGO_ALLOWED_HOSTS",
        "DJANGO_CSRF_TRUSTED_ORIGINS",
        "DJANGO_SECURE_SSL_REDIRECT",
        "DJANGO_SECURE_HSTS_SECONDS",
    ):
        env.pop(name, None)
    env.update({
        name: value
        for name, value in overrides.items()
        if name.startswith("DJANGO_")
    })
    env["PYTHONPATH"] = str(Path(__file__).resolve().parents[2])
    result = subprocess.run(
        [sys.executable, "-c", script],
        cwd=Path(__file__).resolve().parents[2],
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    if result.returncode:
        message = result.stderr.strip()
        raise ImproperlyConfigured(message.splitlines()[-1] if message else "Settings import failed.")
    import json

    return json.loads(result.stdout.strip())


class HealthProbeTests(TestCase):
    def test_liveness_is_independent_of_database(self):
        with patch("apps.platform.health._database_is_available") as database_check:
            response = self.client.get("/health/live")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ok"})
        database_check.assert_not_called()

    def test_readiness_returns_ready_when_database_is_available(self):
        response = self.client.get("/health/ready")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"status": "ready"})

    def test_readiness_returns_generic_503_when_database_is_unavailable(self):
        with patch(
            "apps.platform.health._database_is_available", return_value=False
        ):
            response = self.client.get("/health/ready")

        self.assertEqual(response.status_code, 503)
        self.assertEqual(response.json(), {"status": "not_ready"})
        self.assertNotIn("exception", response.content.decode().lower())

    def test_health_probes_reject_non_get_methods(self):
        self.assertEqual(self.client.post("/health/live").status_code, 405)
        self.assertEqual(self.client.post("/health/ready").status_code, 405)
