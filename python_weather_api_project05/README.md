# Python Weather App (REST API + JSON)

A command-line weather application built with Python, `requests`, and OpenWeatherMap's Current Weather API. It displays a city's temperature in Celsius, humidity, and a short weather description.

## Features

- REST API request using `requests`
- API key loaded from a local `.env` file
- Parses nested JSON fields for temperature, feels-like temperature, humidity, and forecast description
- Handles invalid API keys (401), unknown cities (404), timeouts, connection failures, and other request errors
- Caches successful results for 10 minutes to reduce API calls
- Uses `units=metric` for Celsius

## API source

OpenWeatherMap Current Weather API: https://openweathermap.org/current

Create an OpenWeatherMap account and generate an API key. A newly created key may take some time to become active. If you receive HTTP 401, verify the key and try again later.

## Project structure

```text
python_weather_api_project/
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

`weather_cache.json` is created automatically after the first successful request. `.env` is created by you locally and must never be uploaded.

## Setup (Windows / VS Code)

1. Open this folder in VS Code.
2. Open the terminal.
3. Create a virtual environment (recommended):

   ```powershell
   python -m venv .venv
   .venv\Scripts\activate
   ```

4. Install dependencies:

   ```powershell
   python -m pip install -r requirements.txt
   ```

5. Copy `.env.example` and rename the copy to `.env`.
6. Open `.env` and replace `paste_your_api_key_here` with your real API key:

   ```env
   OPENWEATHER_API_KEY=your_real_api_key_here
   ```

   Do not add quotes unless the provider specifically requires them. Do not share this file or commit it to GitHub.

7. Run the app:

   ```powershell
   python main.py
   ```

8. Enter a city such as `Indore`, `Delhi`, or `Mumbai`.

## Example display (illustrative format, not live weather data)

```text
PYTHON WEATHER APP
Get current temperature, humidity and forecast.

Enter city name (or 'q' to quit): Indore

==========================================
 WEATHER REPORT: Indore, IN
==========================================
Temperature : 29.5 °C
Feels like  : 30.1 °C
Humidity    : 42%
Forecast    : Scattered clouds
==========================================
```

The values above are placeholders to demonstrate the display. Your app will show the live API response when you run it with an active key.

## How the JSON is parsed

The app reads values from nested JSON objects:

- `data["main"]["temp"]` — temperature in Celsius
- `data["main"]["feels_like"]` — feels-like temperature
- `data["main"]["humidity"]` — relative humidity
- `data["weather"][0]["description"]` — short weather description
- `data["name"]` and `data["sys"]["country"]` — resolved city and country

The code uses `.get()` to handle missing optional fields safely.

## API key protection

- The key is stored in `.env`, not directly in `main.py`.
- `python-dotenv` loads the key into an environment variable.
- `.env` is listed in `.gitignore`, so Git does not track it.
- Only `.env.example` with a placeholder is safe to share.
- If a key is accidentally published, revoke it in the OpenWeatherMap account and generate a new one.

## Responsible API usage

The app caches each city's successful response for 10 minutes in `weather_cache.json`. Repeated searches for the same city during that period use the cached result instead of making another API request.

## Submission checklist

- Upload `main.py`, `requirements.txt`, `.env.example`, `.gitignore`, and `README.md` to a public GitHub repository.
- Do not upload `.env` or reveal the API key in screenshots.
- Run the app with a valid key and take a screenshot showing a real city result.
- Include a short note explaining that the key is stored in `.env` and excluded by `.gitignore`.
