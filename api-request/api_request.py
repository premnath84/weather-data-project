import requests

api_key = "84a4d71a74e773dbc02d862eba2883e5"
api_url = f"http://api.weatherstack.com/current?access_key={api_key}&query=New York"

#fetch data from api
def fetch_data():
    print("Fetching weather data from Weatherstack API...")
    try:
        response = requests.get(api_url)
        response.raise_for_status()
        print("API response received successfully.")
        print (response.json())
        # return response.json()

    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        raise

# fetch_data()

def mock_fetch_data():
    return {'request': {'type': 'City', 'query': 'New York, United States of America', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'New York', 'country': 'United States of America', 'region': 'New York', 'lat': '40.714', 'lon': '-74.006', 'timezone_id': 'America/New_York', 'localtime': '2025-06-28 10:13', 'localtime_epoch': 1751105580, 'utc_offset': '-4.0'}, 'current': {'observation_time': '02:13 PM', 'temperature': 21, 'weather_code': 122, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0004_black_low_cloud.png'], 'weather_descriptions': ['Overcast'], 'astro': {'sunrise': '05:28 AM', 'sunset': '08:31 PM', 'moonrise': '08:46 AM', 'moonset': '11:13 PM', 'moon_phase': 'Waxing Crescent', 'moon_illumination': 8}, 'air_quality': {'co': '399.6', 'no2': '14.615', 'o3': '134', 'so2': '4.07', 'pm2_5': '21.09', 'pm10': '22.2', 'us-epa-index': '2', 'gb-defra-index': '2'}, 'wind_speed': 5, 'wind_degree': 179, 'wind_dir': 'S', 'pressure': 1020, 'precip': 0, 'humidity': 93, 'cloudcover': 100, 'feelslike': 21, 'uv_index': 3, 'visibility': 16, 'is_day': 'yes'}}



