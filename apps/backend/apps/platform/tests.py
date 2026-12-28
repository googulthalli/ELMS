from unittest.mock import patch

from django.test import TestCase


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
