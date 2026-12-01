import os
import json
import time
from pathlib import Path

import requests
from dotenv import load_dotenv

# Load API credentials from the local .env file.
load_dotenv()
API_KEY = os.getenv("OPENWEATHER_API_KEY")

BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
CACHE_FILE = Path(__file__).with_name("weather_cache.json")
CACHE_SECONDS = 600  # Reuse a city's result for 10 minutes.
TIMEOUT_SECONDS = 15


def load_cache():
    """Load cached API results. Return an empty dictionary if unavailable."""
    if not CACHE_FILE.exists():
        return {}

    try:
        with CACHE_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)
            return data if isinstance(data, dict) else {}
    except (OSError, json.JSONDecodeError):
        return {}


def save_cache(cache):
    """Save cached results locally."""
    try:
        with CACHE_FILE.open("w", encoding="utf-8") as file:
            json.dump(cache, file, indent=4, ensure_ascii=False)
    except OSError as error:
        print(f"Warning: could not save cache: {error}")


def get_weather(city):
    """Fetch current weather for a city, using a short-lived cache."""
    cache = load_cache()
    cache_key = city.strip().lower()
    now = time.time()

    cached_item = cache.get(cache_key)
    if cached_item and now - cached_item.get("timestamp", 0) < CACHE_SECONDS:
        print("(Showing cached result; refreshes after 10 minutes.)")
        return cached_item.get("data")

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric",
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=TIMEOUT_SECONDS)

        if response.status_code == 401:
            print("Error 401: API key is invalid or not active yet. Check your key and try again later.")
            return None
        if response.status_code == 404:
            print(f"City not found: '{city}'. Check the spelling and try again.")
            return None

        response.raise_for_status()
        data = response.json()

        # Validate the JSON fields needed by this application.
        main_data = data.get("main")
        weather_list = data.get("weather")
        if not isinstance(main_data, dict) or not isinstance(weather_list, list) or not weather_list:
            print("The API response did not contain the expected weather information.")
            return None

        cache[cache_key] = {
            "timestamp": now,
            "data": data,
        }
        save_cache(cache)
        return data

    except requests.exceptions.Timeout:
        print("Request timed out. Check your connection and try again.")
    except requests.exceptions.ConnectionError:
        print("Could not connect to the weather service. Check your internet connection.")
    except requests.exceptions.HTTPError as error:
        print(f"Weather API returned an HTTP error: {error}")
    except requests.exceptions.RequestException as error:
        print(f"Request failed: {error}")
    except ValueError:
        print("The server returned invalid JSON.")

    return None


def display_weather(data):
    """Print a readable summary from the nested JSON response."""
    city_name = data.get("name", "Unknown city")
    country = data.get("sys", {}).get("country", "")
    main_data = data.get("main", {})
    weather = data.get("weather", [{}])[0]

    temperature = main_data.get("temp")
    feels_like = main_data.get("feels_like")
    humidity = main_data.get("humidity")
    description = weather.get("description", "No forecast description available")

    print("\n" + "=" * 42)
    print(f" WEATHER REPORT: {city_name}, {country}")
    print("=" * 42)
    print(f"Temperature : {temperature} °C")
    print(f"Feels like  : {feels_like} °C")
    print(f"Humidity    : {humidity}%")
    print(f"Forecast    : {description.capitalize()}")
    print("=" * 42 + "\n")


def main():
    print("PYTHON WEATHER APP")
    print("Get current temperature, humidity and forecast.\n")

    if not API_KEY:
        print("API key not found.")
        print("Create a .env file using .env.example and add your OpenWeatherMap API key.")
        return

    while True:
        city = input("Enter city name (or 'q' to quit): ").strip()

        if city.lower() in {"q", "quit", "exit"}:
            print("Goodbye!")
            break
        if not city:
            print("Please enter a city name.\n")
            continue

        weather_data = get_weather(city)
        if weather_data:
            display_weather(weather_data)


if __name__ == "__main__":
    main()
