<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">

    <title>Live Weather Dashboard</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            min-height: 100vh;
            background: linear-gradient(135deg, #141e30, #243b55);
            color: white;
            padding: 30px 15px;
        }

        .container {
            max-width: 900px;
            margin: auto;
        }

        h1 {
            text-align: center;
            margin-bottom: 10px;
            font-size: 32px;
        }

        .subtitle {
            text-align: center;
            color: #cbd5e1;
            margin-bottom: 30px;
        }

        .search-box {
            display: flex;
            gap: 10px;
            margin-bottom: 20px;
        }

        input {
            flex: 1;
            padding: 15px;
            border: none;
            border-radius: 10px;
            font-size: 16px;
            outline: none;
        }

        button {
            padding: 15px 22px;
            border: none;
            border-radius: 10px;
            background: #38bdf8;
            color: #082f49;
            font-size: 16px;
            font-weight: bold;
            cursor: pointer;
        }

        button:hover {
            background: #7dd3fc;
        }

        .message {
            text-align: center;
            margin: 15px 0;
            color: #fca5a5;
            min-height: 20px;
        }

        .weather-card {
            display: none;
            background: rgba(255, 255, 255, 0.12);
            border-radius: 20px;
            padding: 30px;
            margin-top: 20px;
            text-align: center;
            backdrop-filter: blur(10px);
        }

        .city {
            font-size: 28px;
            margin-bottom: 10px;
        }

        .weather-icon {
            font-size: 75px;
            margin: 15px 0;
        }

        .temperature {
            font-size: 55px;
            font-weight: bold;
        }

        .description {
            font-size: 20px;
            margin: 10px 0 25px;
            color: #bae6fd;
        }

        .details {
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 15px;
            margin-top: 25px;
        }

        .detail-box {
            background: rgba(255, 255, 255, 0.12);
            padding: 18px;
            border-radius: 12px;
        }

        .detail-box h3 {
            font-size: 15px;
            color: #cbd5e1;
            margin-bottom: 8px;
        }

        .detail-box p {
            font-size: 20px;
            font-weight: bold;
        }

        .forecast-title {
            text-align: center;
            margin: 35px 0 20px;
        }

        .forecast {
            display: grid;
            grid-template-columns: repeat(5, 1fr);
            gap: 12px;
        }

        .forecast-card {
            background: rgba(255, 255, 255, 0.12);
            padding: 18px 8px;
            border-radius: 15px;
            text-align: center;
        }

        .forecast-card h3 {
            font-size: 14px;
            margin-bottom: 12px;
        }

        .forecast-card .icon {
            font-size: 30px;
            margin: 10px 0;
        }

        .forecast-card p {
            font-size: 14px;
            margin-top: 8px;
        }

        .loading {
            display: none;
            text-align: center;
            margin: 20px;
            font-size: 18px;
        }

        footer {
            text-align: center;
            margin-top: 40px;
            color: #94a3b8;
            font-size: 13px;
        }

        @media(max-width: 600px) {

            h1 {
                font-size: 25px;
            }

            .search-box {
                flex-direction: column;
            }

            .details {
                grid-template-columns: 1fr 1fr;
            }

            .forecast {
                grid-template-columns: repeat(2, 1fr);
            }

            .temperature {
                font-size: 45px;
            }
        }
    </style>

</head>

<body>

    <div class="container">

        <h1>🌤️ Weather Dashboard</h1>

        <p class="subtitle">
            Check real-time weather around the world
        </p>

        <div class="search-box">

            <input
                type="text"
                id="cityInput"
                placeholder="Enter city name (e.g. Chennai)"
                aria-label="Enter city name"
            >

            <button onclick="getWeather()">
                Search
            </button>

        </div>

        <p id="message" class="message" role="alert"></p>

        <div id="loading" class="loading">
            Loading weather data...
        </div>

        <div id="weatherCard" class="weather-card">

            <h2 id="cityName" class="city"></h2>

            <div id="weatherIcon" class="weather-icon"></div>

            <div id="temperature" class="temperature"></div>

            <p id="description" class="description"></p>

            <div class="details">

                <div class="detail-box">
                    <h3>💧 Humidity</h3>
                    <p id="humidity"></p>
                </div>

                <div class="detail-box">
                    <h3>💨 Wind Speed</h3>
                    <p id="wind"></p>
                </div>

            </div>

        </div>

        <h2 id="forecastHeading" class="forecast-title"
            style="display:none;">
            5-Day Weather Forecast
        </h2>

        <div id="forecast" class="forecast"></div>

        <footer>
            Weather data provided by Open-Meteo API
        </footer>

    </div>

    <script>

        const cityInput = document.getElementById("cityInput");
        const message = document.getElementById("message");
        const loading = document.getElementById("loading");
        const weatherCard = document.getElementById("weatherCard");
        const forecast = document.getElementById("forecast");
        const forecastHeading = document.getElementById("forecastHeading");

        // Convert weather codes into descriptions and icons

        function getWeatherInfo(code) {

            const weatherTypes = {
                0: ["Clear Sky", "☀️"],
                1: ["Mainly Clear", "🌤️"],
                2: ["Partly Cloudy", "⛅"],
                3: ["Overcast", "☁️"],
                45: ["Foggy", "🌫️"],
                48: ["Foggy", "🌫️"],
                51: ["Light Drizzle", "🌦️"],
                53: ["Drizzle", "🌦️"],
                55: ["Heavy Drizzle", "🌧️"],
                61: ["Light Rain", "🌧️"],
                63: ["Moderate Rain", "🌧️"],
                65: ["Heavy Rain", "⛈️"],
                71: ["Light Snow", "🌨️"],
                73: ["Snow", "❄️"],
                75: ["Heavy Snow", "❄️"],
                80: ["Rain Showers", "🌦️"],
                81: ["Rain Showers", "🌧️"],
                82: ["Heavy Showers", "⛈️"],
                95: ["Thunderstorm", "⛈️"]
            };

            return weatherTypes[code] || ["Unknown Weather", "🌡️"];
        }


        // Main function

        async function getWeather() {

            const city = cityInput.value.trim();

            // Input validation

            if (city === "") {

                message.textContent = "Please enter a city name.";

                weatherCard.style.display = "none";
                forecast.innerHTML = "";
                forecastHeading.style.display = "none";

                cityInput.focus();

                return;
            }

            if (!/^[a-zA-Z\s'-]+$/.test(city)) {

                message.textContent =
                    "Please enter a valid city name.";

                return;
            }

            message.textContent = "";

            loading.style.display = "block";

            weatherCard.style.display = "none";
            forecast.innerHTML = "";
            forecastHeading.style.display = "none";

            try {

                // STEP 1: Get city coordinates

                const geoURL =
                    `https://geocoding-api.open-meteo.com/v1/search?name=${encodeURIComponent(city)}&count=1&language=en&format=json`;

                const geoResponse = await fetch(geoURL);

                if (!geoResponse.ok) {
                    throw new Error("Unable to search for this city.");
                }

                const geoData = await geoResponse.json();

                if (!geoData.results || geoData.results.length === 0) {

                    throw new Error("City not found. Please try another city.");

                }

                const location = geoData.results[0];

                const latitude = location.latitude;
                const longitude = location.longitude;

                // STEP 2: Fetch weather information

                const weatherURL =
                    `https://api.open-meteo.com/v1/forecast?latitude=${latitude}&longitude=${longitude}&current=temperature_2m,relative_humidity_2m,apparent_temperature,is_day,precipitation,weather_code,wind_speed_10m&daily=weather_code,temperature_2m_max,temperature_2m_min&timezone=auto&forecast_days=5`;

                const weatherResponse = await fetch(weatherURL);

                if (!weatherResponse.ok) {
                    throw new Error("Unable to fetch weather data.");
                }

                const weatherData = await weatherResponse.json();

                // STEP 3: Display current weather

                displayWeather(location, weatherData);

                // STEP 4: Display 5-day forecast

                displayForecast(weatherData);

            }

            catch (error) {

                message.textContent = error.message;

                weatherCard.style.display = "none";
                forecast.innerHTML = "";
                forecastHeading.style.display = "none";

            }

            finally {

                loading.style.display = "none";

            }

        }


        // Display current weather

        function displayWeather(location, data) {

            const current = data.current;

            const weatherInfo =
                getWeatherInfo(current.weather_code);

            document.getElementById("cityName").textContent =
                `${location.name}, ${location.country}`;

            document.getElementById("weatherIcon").textContent =
                weatherInfo[1];

            document.getElementById("temperature").textContent =
                `${Math.round(current.temperature_2m)}°C`;

            document.getElementById("description").textContent =
                weatherInfo[0];

            document.getElementById("humidity").textContent =
                `${current.relative_humidity_2m}%`;

            document.getElementById("wind").textContent =
                `${current.wind_speed_10m} km/h`;

            weatherCard.style.display = "block";

        }


        // Display 5-day forecast dynamically

        function displayForecast(data) {

            const daily = data.daily;

            forecast.innerHTML = "";

            forecastHeading.style.display = "block";

            for (let i = 0; i < daily.time.length; i++) {

                const info =
                    getWeatherInfo(daily.weather_code[i]);

                const date = new Date(
                    daily.time[i] + "T12:00:00"
                );

                const day = date.toLocaleDateString(
                    "en-US",
                    { weekday: "short" }
                );

                const card = document.createElement("div");

                card.className = "forecast-card";

                card.innerHTML = `

                    <h3>${day}</h3>

                    <div class="icon">
                        ${info[1]}
                    </div>

                    <p>${info[0]}</p>

                    <p>
                        <strong>
                            ${Math.round(daily.temperature_2m_max[i])}°C
                        </strong>
                    </p>

                    <p>
                        ${Math.round(daily.temperature_2m_min[i])}°C
                    </p>

                `;

                forecast.appendChild(card);

            }

        }


        // Search when Enter key is pressed

        cityInput.addEventListener("keydown", function(event) {

            if (event.key === "Enter") {

                getWeather();

            }

        });


        // Load Chennai weather initially

        cityInput.value = "Chennai";

        getWeather();

    </script>

</body>

</html>
