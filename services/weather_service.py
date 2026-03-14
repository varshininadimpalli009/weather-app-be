import requests
import os
from datetime import datetime

# Existing BASE_URL for current weather
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"
# New URL for Forecast
FORECAST_URL = "https://api.openweathermap.org/data/2.5/forecast"

def get_weather_data(city):
    api_key = os.getenv("OPENWEATHER_API_KEY")
    params = {"q": city, "appid": api_key, "units": "metric"}

    # 1. Get Current Weather
    curr_resp = requests.get(BASE_URL, params=params)
    if curr_resp.status_code != 200:
        return None
    
    curr_data = curr_resp.json()

    # 2. Get 5-Day Forecast
    fore_resp = requests.get(FORECAST_URL, params=params)
    forecast_list = []
    
    if fore_resp.status_code == 200:
        fore_data = fore_resp.json()
        # Filter for mid-day (12:00:00) to get one icon/temp per day
        for entry in fore_data['list']:
            if "12:00:00" in entry['dt_txt']:
                date_obj = datetime.strptime(entry['dt_txt'], '%Y-%m-%d %H:%M:%S')
                forecast_list.append({
                    "day": date_obj.strftime('%a'), # e.g., "Mon"
                    "temp_max": round(entry['main']['temp_max']),
                    "temp_min": round(entry['main']['temp_min']),
                    "condition": entry['weather'][0]['main'],
                    "icon": entry['weather'][0]['icon']
                })

    return {
        "current": {
            "city": curr_data["name"],
            "temperature": round(curr_data["main"]["temp"]),
            "description": curr_data["weather"][0]["description"],
            "humidity": curr_data["main"]["humidity"],
            "wind_speed": curr_data["wind"]["speed"],
            "icon": curr_data["weather"][0]["icon"]
        },
        "forecast": forecast_list
    }