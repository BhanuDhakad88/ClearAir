# 🌿 ClearAir – Smart Winter Practice Planner

Breathe Better. Practice Smarter.

ClearAir is an air-quality awareness and outdoor practice planning application that helps students and sports enthusiasts make informed decisions before heading outdoors.

## The Problem

People often plan outdoor activities without checking the air quality around them. Poor air quality can affect outdoor exercise and physical activities.

ClearAir aims to make air-quality information easier to understand and help users identify comparatively better times for outdoor practice.

## Our Solution

ClearAir combines real-time air-quality information with hourly forecasts to provide useful insights for outdoor activity planning.

## Features

1. Live Air Quality
   - Search for any supported city.
   - View the latest available AQI information.

2. Smart Practice Planner
   - Identifies the upcoming hour with the lowest forecast AQI.
   - Provides a practice-time recommendation.

3. Hourly AQI Forecast
   - Displays upcoming hourly AQI values.
   - Uses colors to make AQI levels easier to understand.

4. Pollutant Information
   - PM2.5 levels.
   - PM10 levels.

5. Practice Guidance
   - Provides simple guidance based on air-quality categories.

## Technology Stack

Frontend:
- HTML5
- CSS3
- JavaScript

Backend:
- Python
- AWS Lambda-compatible handler

AWS Technologies:
- AWS Lambda
- Amazon API Gateway
- AWS SAM CLI
- Docker

Data Source:
- Open-Meteo Geocoding API
- Open-Meteo Air Quality API

## How It Works

1. User enters a city name.
2. Frontend sends a request to the backend.
3. AWS Lambda processes the request.
4. Backend retrieves location and air-quality information from Open-Meteo.
5. AQI values and hourly forecasts are processed.
6. ClearAir displays the results and practice recommendation.

## Project Architecture

```text
User
  |
  v
Frontend
(HTML, CSS, JavaScript)
  |
  v
API Gateway
  |
  v
AWS Lambda
(Python)
  |
  v
Open-Meteo API
  |
  v
AQI Processing
  |
  v
Dashboard
```

Note: AWS Lambda and API Gateway are currently tested locally using AWS SAM CLI. The application has not been deployed to AWS Cloud.

## Project Structure

```text
ClearAir/
|
|-- backend/
|   |-- app.py
|   |-- tests/
|       |-- test_app.py
|
|-- frontend/
|   |-- index.html
|   |-- style.css
|   |-- script.js
|
|-- .github/
|   |-- workflows/
|       |-- tests.yml
|
|-- template.yaml
|-- event.json
|-- .gitignore
|-- README.md
|-- CONTRIBUTING.md
|-- LICENSE
```

## Run Locally

### Requirements

- Python
- Docker Desktop
- AWS SAM CLI
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/BhanuDhakad88/ClearAir.git
cd ClearAir
```

### 2. Build the Application

```bash
sam build
```

### 3. Start the Backend

```bash
sam local start-api --template-file template.yaml
```

Backend API:

```text
http://127.0.0.1:3000/air-quality
```

### 4. Start the Frontend

Open another terminal and run:

```bash
python -m http.server 5500 --directory frontend
```

### 5. Open ClearAir

Visit:

```text
http://127.0.0.1:5500
```

Enter a city name and click Check AQI.

## API Endpoint

Method: GET

```text
/air-quality?city=Indore
```

The API provides current AQI, pollutant levels, hourly forecasts and the recommended upcoming practice time.

## Data Source

ClearAir uses Open-Meteo Geocoding API and Air Quality API to retrieve location and air-quality information.

Data availability and forecast accuracy depend on the external provider.

## Future Improvements

- Automatic location detection.
- Historical AQI trends.
- Weather-based practice recommendations.
- Improved mobile experience.
- Notifications for changing air quality.

## Disclaimer

Air-quality information is indicative and not medical advice. Forecast values may differ from actual local conditions. Users should follow official local air-quality advisories.

## Developer

Bhanu Dhakad

B.Tech CSE (AI/ML)

GitHub: https://github.com/BhanuDhakad88

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

ClearAir – Know Your Air. Plan Your Practice. 🌿

## Automated Tests

ClearAir includes automated backend tests using Python's built-in `unittest` framework.

Run the tests locally:

```bash
python -m unittest discover -s backend/tests -v
```
