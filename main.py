
# Weather App with Live OpenWeather API

import os
import time
from datetime import datetime

import requests
from dotenv import load_dotenv


# Load API key from environment file
load_dotenv()

API_KEY = os.getenv("OPENWEATHER_KEY")

CURRENT_URL = "https://api.openweathermap.org/data/2.5/weather"
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

CACHE = {}
CACHE_TTL = 600


# Fetch data from the weather API
def fetch_weather_data(url, city):

    if not API_KEY:
        print("API key not found. Please check your .env file.")
        return None

    cache_key = (url, city.strip().lower())
    current_time = time.monotonic()

    # Return cached data if it is still fresh
    if cache_key in CACHE:
        saved_time, saved_data = CACHE[cache_key]

        if current_time - saved_time < CACHE_TTL:
            print("Using recently saved weather data.")
            return saved_data

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(
            url,
            params=params,
            timeout=10
        )

        if response.status_code == 404:
            print("City not found. Please check the city name.")
            return None

        if response.status_code == 401:
            print("Invalid or inactive API key.")
            return None

        if response.status_code == 429:
            print("API request limit reached. Please try later.")
            return None

        response.raise_for_status()

        data = response.json()

        CACHE[cache_key] = (current_time, data)

        return data

    except requests.exceptions.RequestException:
        print("Network problem. Please check your internet connection.")
        return None

    except ValueError:
        print("Unable to read the API response.")
        return None


# Display current weather information
def display_current_weather(data):

    print("\n========== CURRENT WEATHER ==========")

    city_name = data.get("name", "Unknown")
    country = data.get("sys", {}).get("country", "")

    main_data = data.get("main", {})
    weather_list = data.get("weather") or [{}]
    wind_data = data.get("wind", {})

    print("City:", city_name, country)
    print("Temperature:", main_data.get("temp", "N/A"), "°C")
    print("Feels Like:", main_data.get("feels_like", "N/A"), "°C")
    print("Humidity:", main_data.get("humidity", "N/A"), "%")
    print("Weather:", weather_list[0].get("description", "N/A"))
    print("Wind Speed:", wind_data.get("speed", "N/A"), "m/s")

    print("=" * 37)


# Display the five-day forecast
def display_forecast(data):

    print("\n========== FIVE-DAY FORECAST ==========")

    entries = data.get("list", [])

    if not entries:
        print("Forecast information is unavailable.")
        return

    daily_forecasts = {}

    # Select the forecast closest to midday for each date
    for entry in entries:

        date_text = entry.get("dt_txt", "")

        try:
            forecast_time = datetime.strptime(
                date_text,
                "%Y-%m-%d %H:%M:%S"
            )
        except ValueError:
            continue

        forecast_date = forecast_time.date()

        distance_from_midday = abs(
            forecast_time.hour * 60 + forecast_time.minute - 720
        )

        if (
            forecast_date not in daily_forecasts
            or distance_from_midday < daily_forecasts[forecast_date][0]
        ):
            daily_forecasts[forecast_date] = (
                distance_from_midday,
                entry
            )

    print("-" * 65)
    print(f"{'Date':<18}{'Temperature':<18}{'Weather'}")
    print("-" * 65)

    for forecast_date in sorted(daily_forecasts)[:5]:

        entry = daily_forecasts[forecast_date][1]

        temperature = entry.get("main", {}).get("temp", "N/A")
        weather_list = entry.get("weather") or [{}]
        description = weather_list[0].get("description", "N/A")

        date_label = forecast_date.strftime("%d-%m-%Y")

        if isinstance(temperature, (int, float)):
            temperature = f"{temperature:.1f} °C"
        else:
            temperature = "N/A"

        print(
            f"{date_label:<18}"
            f"{temperature:<18}"
            f"{description}"
        )

    print("-" * 65)


# Main application
def main():

    if not API_KEY:
        print("API key missing. Please add OPENWEATHER_KEY to .env.")
        return

    print("\n===== LIVE WEATHER APPLICATION =====")
    print("Enter a city name to check its weather.")
    print("Press Enter without typing to exit.")

    while True:

        city = input("\nEnter city name: ").strip()

        if not city:
            print("\nThank you for using the Weather App!")
            break

        current_data = fetch_weather_data(CURRENT_URL, city)

        if current_data is None:
            continue

        display_current_weather(current_data)

        forecast_data = fetch_weather_data(FORECAST_URL, city)

        if forecast_data is not None:
            display_forecast(forecast_data)


if __name__ == "__main__":
    main()
