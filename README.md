# 🌤️ Weather App - Command Line Edition

A simple, beginner-friendly Python weather application that fetches and displays real-time weather data for any city using the OpenWeatherMap API.

## Features ✨

- 🌍 **Real-time Weather Data**: Get current weather conditions for any city
- 🌡️ **Temperature Display**: Shows both actual and "feels like" temperature
- 💧 **Humidity & Pressure**: Complete weather metrics
- 🌬️ **Wind Speed**: Get wind information
- 🎯 **Simple Interface**: Easy-to-use command-line interface
- ❌ **Error Handling**: Graceful handling of API errors and invalid inputs

## Requirements 📋

- Python 3.6+
- Internet connection
- Free OpenWeatherMap API key

## Installation 🚀

### 1. Clone the Repository
```bash
git clone https://github.com/YOUR_USERNAME/weather-app.git
cd weather-app
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Get Your API Key
1. Visit [OpenWeatherMap](https://openweathermap.org/api)
2. Sign up for a free account
3. Go to API Keys section
4. Copy your API key

### 4. Configure Your API Key
Open `weather_app.py` and replace:
```python
API_KEY = "YOUR_API_KEY_HERE"
```
with your actual API key:
```python
API_KEY = "abc123xyz789..."
```

## Usage 🎯

Run the application:
```bash
python weather_app.py
```

Example session:
```
==================================================
🌤️  WEATHER APP - Command Line Edition
==================================================

Enter city name (or 'quit' to exit): Mumbai

⏳ Fetching weather for Mumbai...

==================================================
🌍 Weather in Mumbai, India
==================================================
🌡️  Temperature: 28°C (feels like 30°C)
💧 Humidity: 75%
🌬️  Wind Speed: 5.2 m/s
🔽 Pressure: 1013 hPa
☁️  Condition: Clear sky
==================================================
```

## How It Works 🔧

1. **User Input**: You enter a city name
2. **API Request**: The app sends a request to OpenWeatherMap API
3. **Data Processing**: The response is parsed and extracted
4. **Display**: Weather data is beautifully formatted and displayed

## Code Structure 📁

```
weather-app/
├── weather_app.py          # Main application file
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Key Functions 🔑

### `get_weather(city_name)`
- Fetches weather data from the API
- Handles errors gracefully
- Returns JSON data or None

### `display_weather(weather_data)`
- Formats and displays weather information
- Extracts relevant data from API response

### `main()`
- Runs the main application loop
- Handles user input

## Error Handling ⚠️

The app handles several common errors:
- **City not found**: When you enter an invalid city name
- **Connection errors**: When internet is unavailable
- **API errors**: When there's an issue with the API

## Supported Units 🌡️

By default, the app uses **Celsius**. To change to Fahrenheit:

Open `weather_app.py` and change:
```python
"units": "metric"  # Celsius
```
to:
```python
"units": "imperial"  # Fahrenheit
```

## Future Enhancements 🚀

- [ ] GUI interface with Tkinter
- [ ] Multi-city weather comparison
- [ ] Hourly and daily forecasts
- [ ] Weather alerts and notifications
- [ ] Save favorite cities
- [ ] Export weather data to CSV/JSON
- [ ] GPS-based location detection

## Learning Outcomes 📚

This project teaches:
- API integration and REST calls
- JSON data parsing
- Error handling with try/except
- Python functions and loops
- String formatting
- User input validation

## Troubleshooting 🔧

### "ModuleNotFoundError: No module named 'requests'"
```bash
pip install requests
```

### "City not found" error
- Check the spelling of the city
- Try using the English name (e.g., "Mumbai" not "मुंबई")

### "401 Unauthorized" error
- Your API key is incorrect or expired
- Get a new one from OpenWeatherMap

### "Connection error"
- Check your internet connection
- Verify the API base URL is correct

## License 📄

This project is open source and available under the MIT License.

## Author 👨‍💻

Created as a beginner Python internship project.

## Resources 📚

- [OpenWeatherMap API Docs](https://openweathermap.org/api)
- [Python Requests Library](https://requests.readthedocs.io/)
- [Python Documentation](https://docs.python.org/3/)

---

**Happy Weather Checking!** 🌤️
