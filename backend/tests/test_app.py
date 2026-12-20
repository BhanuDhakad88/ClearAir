import json
import unittest
from unittest.mock import patch

from backend.app import lambda_handler


class FakeResponse:
    def __init__(self, data):
        self.data = json.dumps(data).encode()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def read(self):
        return self.data


class TestClearAir(unittest.TestCase):

    @patch("backend.app.urllib.request.urlopen")
    def test_successful_aqi_response(self, mock_urlopen):

        geo_data = {
            "results": [
                {
                    "name": "Bhopal",
                    "country": "India",
                    "latitude": 23.25,
                    "longitude": 77.41,
                }
            ]
        }

        air_data = {
            "current": {
                "time": "2026-12-20T10:00",
                "us_aqi": 86,
                "pm2_5": 26.5,
                "pm10": 27.7,
            },
            "hourly": {
                "time": ["2026-12-20T10:00", "2026-12-20T11:00", "2026-12-20T12:00"],
                "us_aqi": [86, 80, 90],
            },
        }

        mock_urlopen.side_effect = [FakeResponse(geo_data), FakeResponse(air_data)]

        event = {"queryStringParameters": {"city": "Bhopal"}}

        result = lambda_handler(event, None)
        body = json.loads(result["body"])

        self.assertEqual(result["statusCode"], 200)
        self.assertEqual(body["city"], "Bhopal")
        self.assertEqual(body["aqi"], 86)
        self.assertEqual(body["category"], "Moderate")
        self.assertEqual(body["pm2_5"], 26.5)
        self.assertEqual(body["best_practice_time"]["aqi"], 80)

    @patch("backend.app.urllib.request.urlopen")
    def test_city_not_found(self, mock_urlopen):

        mock_urlopen.return_value = FakeResponse({"results": []})

        result = lambda_handler(
            {"queryStringParameters": {"city": "UnknownCity"}}, None
        )

        body = json.loads(result["body"])

        self.assertEqual(result["statusCode"], 404)
        self.assertEqual(body["error"], "City not found")

    @patch("backend.app.urllib.request.urlopen")
    def test_aqi_unavailable(self, mock_urlopen):

        geo_data = {
            "results": [
                {
                    "name": "Bhopal",
                    "country": "India",
                    "latitude": 23.25,
                    "longitude": 77.41,
                }
            ]
        }

        air_data = {
            "current": {"time": "2026-12-20T10:00", "us_aqi": None},
            "hourly": {"time": [], "us_aqi": []},
        }

        mock_urlopen.side_effect = [FakeResponse(geo_data), FakeResponse(air_data)]

        result = lambda_handler({"queryStringParameters": {"city": "Bhopal"}}, None)

        body = json.loads(result["body"])

        self.assertEqual(result["statusCode"], 503)
        self.assertEqual(body["error"], "AQI data unavailable")

    @patch("backend.app.urllib.request.urlopen")
    def test_api_failure(self, mock_urlopen):

        mock_urlopen.side_effect = Exception("Connection failed")

        result = lambda_handler({"queryStringParameters": {"city": "Bhopal"}}, None)

        body = json.loads(result["body"])

        self.assertEqual(result["statusCode"], 500)
        self.assertEqual(body["error"], "Unable to fetch air quality data")


if __name__ == "__main__":
    unittest.main()
