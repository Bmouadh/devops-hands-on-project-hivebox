import os
import sys
import unittest
from pathlib import Path
from typing import Any
from unittest.mock import call, patch

from fastapi.testclient import TestClient

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "app"))

from app import main


class TestEndpoints(unittest.TestCase):
    """Tests for the application's HTTP endpoints."""

    def setUp(self):
        """Create a test client for the application."""
        self.client = TestClient(main.app)

    def test_version_returns_app_version(self):
        """Return the configured application version."""
        with patch.dict(os.environ, {"APP_VERSION": "test-version"}):
            response = self.client.get("/version")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"version": "test-version"})

    def test_temperature_averages_temperature_sensors_across_boxes(self):
        """Average measured temperatures across boxes, excluding other sensors."""
        sensors_by_box: dict[str, list[dict[str, Any]]] = {
            "box-1": [
                {
                    "title": "Temperatur",
                    "unit": "°C",
                    "lastMeasurement": {"value": "10"},
                },
                {
                    "title": "Humidity",
                    "unit": "%",
                    "lastMeasurement": {"value": "80"},
                },
                {"title": "Temperatur", "unit": "°C"},
            ],
            "box-2": [
                {
                    "title": "Temperature",
                    "unit": "°C",
                    "lastMeasurement": {"value": "20"},
                },
            ],
        }

        with (
            patch.object(
                main.sensebox,
                "get_sensebox_ids",
                return_value=list(sensors_by_box),
            ),
            patch.object(
                main.sensebox,
                "get_sensors_data",
                side_effect=sensors_by_box.values(),
            ) as get_sensors_data,
        ):
            response = self.client.get("/temperature")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"average_temperature": 15.0, "status": "Good"})
        get_sensors_data.assert_has_calls([call("box-1"), call("box-2")])

    def test_temperature_returns_none_when_no_measurements_are_available(self):
        """Return None when no temperature measurements are available."""
        with (
            patch.object(
                main.sensebox,
                "get_sensebox_ids",
                return_value=["box-1"],
            ),
            patch.object(
                main.sensebox,
                "get_sensors_data",
                return_value=[{"unit": "%", "lastMeasurement": {"value": "80"}}],
            ),
        ):
            response = self.client.get("/temperature")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"average_temperature": None, "status": "No Data"})


if __name__ == "__main__":
    unittest.main()
