# Weather App with Live OpenWeather API

## About the Project
A Python-based weather application that fetches real-time weather information and five-day forecasts for different cities using the OpenWeather API.

## Features
- Search weather by city name.
- Display current temperature in Celsius.
- Show humidity and weather conditions.
- Display wind speed.
- Provide a five-day weather forecast.
- Handle invalid city names and API errors.
- Cache weather results to reduce unnecessary API requests.

## Technologies Used
- Python 3.13
- Requests
- Python-dotenv
- OpenWeather API
- JSON
- Visual Studio Code

## API Used
[OpenWeather API](https://openweathermap.org/api)

The application uses:
- Current Weather API
- 5 Day / 3 Hour Forecast API

## Project Structure

```text
Weather-App-OpenWeather-API/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── weather_screenshot.png
```

## How to Run

1. Install Python 3 or newer.
2. Clone or download this repository.
3. Open the project folder in VS Code.
4. Create a virtual environment:

```bash
python -m venv .venv
```

5. Activate the virtual environment on Windows:

```powershell
.venv\Scripts\Activate.ps1
```

6. Install the required libraries:

```bash
pip install -r requirements.txt
```

7. Create a `.env` file in the project folder and add your own OpenWeather API key:

```text
OPENWEATHER_KEY=your_api_key_here
```

8. Run the application:

```bash
python main.py
```

9. Enter a city name to view its weather information. Press Enter without entering a city name to exit.

## Security
- The API key is stored in a local `.env` file.
- Python-dotenv loads the key securely.
- The `.env` file is excluded using `.
