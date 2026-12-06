"""Weather app using OpenWeatherMap Current Weather API.
Set OPENWEATHER_API_KEY before running.
"""
import os
import requests

API_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city, api_key):
    response = requests.get(
        API_URL,
        params={"q": city, "appid": api_key, "units": "metric"},
        timeout=15
    )
    if response.status_code == 404:
        raise ValueError("City not found. Check the spelling and try again.")
    if response.status_code == 401:
        raise ValueError("API key is invalid or not active yet.")
    response.raise_for_status()
    return response.json()

def main():
    api_key = os.getenv("OPENWEATHER_API_KEY", "").strip()
    if not api_key:
        print("API key not found.")
        print("Set the OPENWEATHER_API_KEY environment variable first.")
        print("Windows CMD example: set OPENWEATHER_API_KEY=your_api_key")
        return
    print("===== LIVE WEATHER APP =====")
    while True:
        city = input("\nEnter city name (or 'exit'): ").strip()
        if city.lower() == "exit":
            break
        if not city:
            print("Please enter a city.")
            continue
        try:
            data = get_weather(city, api_key)
            weather = data["weather"][0]
            print("\n--- Weather Report ---")
            print("City:", data["name"], data["sys"].get("country", ""))
            print("Condition:", weather.get("description", "").title())
            print(f"Temperature: {data['main']['temp']} °C")
            print(f"Feels like: {data['main']['feels_like']} °C")
            print(f"Humidity: {data['main']['humidity']}%")
            print(f"Wind speed: {data['wind'].get('speed', 0)} m/s")
        except ValueError as error:
            print(error)
        except requests.RequestException as error:
            print("Could not connect to the weather service:", error)

if __name__ == "__main__":
    main()
