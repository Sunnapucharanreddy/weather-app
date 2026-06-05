import requests
import json

API_KEY = "564036e9197bb0f72e1adc7fe2c0af6f"
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city_name):
    params = {
        "q": city_name,
        "appid": API_KEY,
        "units": "metric"
    }
    
    try:
        response = requests.get(BASE_URL, params=params)
        
        if response.status_code == 200:
            return response.json()
        elif response.status_code == 404:
            print("❌ City not found! Please check the spelling and try again.")
            return None
        else:
            print(f"❌ Error: {response.status_code}")
            return None
    
    except requests.exceptions.ConnectionError:
        print("❌ Connection error! Please check your internet connection.")
        return None
    except Exception as e:
        print(f"❌ An error occurred: {e}")
        return None

def display_weather(weather_data):
    if weather_data is None:
        return
    
    city = weather_data["name"]
    country = weather_data["sys"]["country"]
    temperature = weather_data["main"]["temp"]
    feels_like = weather_data["main"]["feels_like"]
    humidity = weather_data["main"]["humidity"]
    pressure = weather_data["main"]["pressure"]
    weather_description = weather_data["weather"][0]["description"]
    wind_speed = weather_data["wind"]["speed"]
    
    print("\n" + "="*50)
    print(f"🌍 Weather in {city}, {country}")
    print("="*50)
    print(f"🌡️  Temperature: {temperature}°C (feels like {feels_like}°C)")
    print(f"💧 Humidity: {humidity}%")
    print(f"🌬️  Wind Speed: {wind_speed} m/s")
    print(f"🔽 Pressure: {pressure} hPa")
    print(f"☁️  Condition: {weather_description.capitalize()}")
    print("="*50 + "\n")

def main():
    print("\n" + "="*50)
    print("🌤️  WEATHER APP - Command Line Edition")
    print("="*50)
    
    while True:
        city = input("\nEnter city name (or 'quit' to exit): ").strip()
        
        if city.lower() == 'quit':
            print("👋 Thanks for using Weather App! Goodbye!")
            break
        
        if not city:
            print("❌ Please enter a valid city name!")
            continue
        
        print(f"\n⏳ Fetching weather for {city}...")
        weather_data = get_weather(city)
        display_weather(weather_data)

if __name__ == "__main__":
    main()