import json
import urllib.request
import urllib.parse


def response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json",
            "Access-Control-Allow-Origin": "*",
        },
        "body": json.dumps(body),
    }


def lambda_handler(event, context):
    try:
        params = event.get("queryStringParameters") or {}
        city = params.get("city", "Bhopal")

        # Find city coordinates
        query = urllib.parse.urlencode({"name": city, "count": 1})
        geo_url = "https://geocoding-api.open-meteo.com/v1/search?" + query

        with urllib.request.urlopen(geo_url, timeout=10) as res:
            geo_data = json.loads(res.read().decode())

        if not geo_data.get("results"):
            return response(404, {"error": "City not found"})

        location = geo_data["results"][0]

        latitude = location["latitude"]
        longitude = location["longitude"]

        # Fetch air quality
        params = urllib.parse.urlencode(
            {
                "latitude": latitude,
                "longitude": longitude,
                "current": "us_aqi,pm2_5,pm10",
                "hourly": "us_aqi",
                "forecast_hours": 12,
                "timezone": "auto",
            }
        )

        air_url = "https://air-quality-api.open-meteo.com/v1/air-quality?" + params

        with urllib.request.urlopen(air_url, timeout=10) as res:
            air_data = json.loads(res.read().decode())

        current = air_data.get("current", {})
        hourly = air_data.get("hourly", {})

        forecast_times = hourly.get("time", [])
        forecast_aqi = hourly.get("us_aqi", [])

        hourly_forecast = []
        current_time = current.get("time")

        for time, value in zip(forecast_times, forecast_aqi):
         if value is not None and (not current_time or time > current_time):
           hourly_forecast.append({"time": time, "aqi": value})
        

        best_practice_time = None

        if hourly_forecast:
            best_slot = min(
                hourly_forecast,
                key=lambda item: item["aqi"]
            )

            if best_slot["aqi"] <= 100:
                best_practice_time = best_slot
        aqi = current.get("us_aqi")

        if aqi is None:
            return response(503, {"error": "AQI data unavailable"})

        if aqi <= 50:
            category = "Good"
        elif aqi <= 100:
            category = "Moderate"
        elif aqi <= 150:
            category = "Unhealthy for Sensitive Groups"
        elif aqi <= 200:
            category = "Unhealthy"
        elif aqi <= 300:
            category = "Very Unhealthy"
        else:
            category = "Hazardous"

        return response(
            200,
            {
                "city": location["name"],
                "country": location.get("country"),
                "latitude": latitude,
                "longitude": longitude,
                "aqi": aqi,
                "category": category,
                "pm2_5": current.get("pm2_5"),
                "pm10": current.get("pm10"),
                "updated_at": current.get("time"),
                "hourly_forecast": hourly_forecast,
                "best_practice_time": best_practice_time,
                "source": "Open-Meteo",
            },
        )

    except Exception as error:
        return response(
            500, {"error": "Unable to fetch air quality data", "details": str(error)}
        )
