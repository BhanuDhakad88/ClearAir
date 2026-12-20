const API_URL = "http://127.0.0.1:3000/air-quality";

async function getAirQuality() {
    const cityInput = document.getElementById("cityInput");
    const searchBtn = document.getElementById("searchBtn");
    const status = document.getElementById("statusMessage");

    const city = cityInput.value.trim();

    if (!city) {
        status.textContent = "Please enter a city name.";
        return;
    }

    searchBtn.disabled = true;
    searchBtn.textContent = "Checking...";
    status.textContent = "Fetching latest air quality data...";

    try {
        const response = await fetch(
            `${API_URL}?city=${encodeURIComponent(city)}`
        );

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Unable to fetch AQI data.");
        }

        updateDashboard(data);
        status.textContent = "Air quality data loaded successfully.";

    } catch (error) {
        status.textContent = error.message;
        console.error("AQI Error:", error);

    } finally {
        searchBtn.disabled = false;
        searchBtn.textContent = "Check AQI →";
    }
}

function updateDashboard(data) {
    document.getElementById("cityName").textContent =
        `${data.city}, ${data.country}`;

    document.getElementById("aqiValue").textContent = data.aqi;

    document.getElementById("aqiCategory").textContent =
        data.category;

    document.getElementById("pm25").textContent =
        data.pm2_5 ?? "--";

    document.getElementById("pm10").textContent =
        data.pm10 ?? "--";

    document.getElementById("updatedAt").textContent =
        `Last updated: ${data.updated_at || "Unavailable"} | Source: ${data.source}`;

    const description = document.getElementById("aqiDescription");
    const recommendation = document.getElementById("recommendation");
    const aqiNumber = document.getElementById("aqiValue");

    let advice = "";
    let color = "";

    if (data.aqi <= 50) {
        advice = "Air quality is good. Outdoor practice is generally suitable.";
        color = "#65e6a5";
    } else if (data.aqi <= 100) {
        advice = "Air quality is moderate. Most people can practice outdoors; sensitive individuals should take care.";
        color = "#f5d76e";
    } else if (data.aqi <= 150) {
        advice = "Sensitive individuals should reduce prolonged outdoor exertion.";
        color = "#f5a65b";
    } else if (data.aqi <= 200) {
        advice = "Consider moving outdoor practice indoors or reducing exertion.";
        color = "#ff7777";
    } else if (data.aqi <= 300) {
        advice = "Avoid outdoor practice. Choose an indoor activity.";
        color = "#c58aff";
    } else {
        advice = "Hazardous air quality. Avoid outdoor physical activity.";
        color = "#ff5555";
    }

    description.textContent = "US AQI: " + data.aqi;
    recommendation.textContent = "🏃 Practice guidance: " + advice;
    aqiNumber.style.color = color;
    document.getElementById("aqiCategory").style.color = color;
    // Best time to practice
    const bestTime = data.best_practice_time;
    const bestTimeElement = document.getElementById("bestPracticeTime");
    const bestDetailsElement = document.getElementById("bestPracticeDetails");

    if (bestTime) {
        bestTimeElement.textContent = bestTime.time.slice(11, 16);
        bestDetailsElement.textContent =
            `Forecast AQI: ${bestTime.aqi} — Lowest AQI among upcoming hours.`;
    } else {
        bestTimeElement.textContent = "No suitable slot found";
        bestDetailsElement.textContent =
            "Consider indoor practice based on the current forecast.";
    }

    // Hourly forecast with AQI color coding
    const forecastList = document.getElementById("forecastList");

    forecastList.innerHTML = "";

    function getAQIColor(aqi) {
        if (aqi <= 50) return "#65e6a5";
        if (aqi <= 100) return "#f5d76e";
        if (aqi <= 150) return "#f5a65b";
        if (aqi <= 200) return "#ff7777";
        if (aqi <= 300) return "#c58aff";
        return "#ff5555";
    }

    (data.hourly_forecast || []).forEach(item => {
        const forecastItem = document.createElement("div");
        forecastItem.className = "forecast-item";

        const color = getAQIColor(item.aqi);

        forecastItem.innerHTML = `
        <span>${item.time.slice(11, 16)}</span>
        <strong style="color: ${color}">
            AQI ${item.aqi}
        </strong>
    `;

        forecastList.appendChild(forecastItem);
    });
}

// Search when Enter is pressed
document.getElementById("cityInput").addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
        getAirQuality();
    }
});

// Load default city
getAirQuality();