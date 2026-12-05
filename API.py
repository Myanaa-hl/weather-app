import requests

wide = 40
#place
def get_coordinates(user_input) :
    geo_url = "https://geocoding-api.open-meteo.com/v1/search"
    
    geo_params = {
        "name" : user_input,
        "count" : 1,
        "language" : "en",
        "format" : "json"
        }
    try :
        response = requests.get(geo_url, params=geo_params, timeout=5)
        response.raise_for_status()
        data = response.json()
        results = data.get("results")
        if not results :
            return None
        return results[0]
    except requests.exceptions.RequestException as e : 
        print(f"API ERROR {e}")
        return None
    except ValueError :
        print("Invalid JSON")
        return None
    
    
#weather
def get_weather(latitude, longitude) :
              
    weather_url = "https://api.open-meteo.com/v1/forecast"
    weather_params = {
    "latitude": latitude,
    "longitude": longitude,
    "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
    }
    try :
        weather_response = requests.get(weather_url, params=weather_params, timeout=5)
        weather_response.raise_for_status()
        weather_data = weather_response.json()
    except requests.exceptions.RequestException as e :
        print(f"API ERROR {e}")
        return None
    if weather_data is None or "current" not in weather_data :
        print("The Data is Not Available")
        return None
    return weather_data
    
#result
def show_weather(place, current) :
    country = place.get("country","-")
    name = place["name"]
                
    print(f"Country         :   {country}")
    print(f"City            :   {name}")
    print(f"Latitude        :   {place['latitude']}")
    print(f"Longitude       :   {place['longitude']}")
    print(f"Temperature     :   {current['temperature_2m']}°C")
    print(f"Humidity        :   {current['relative_humidity_2m']}%")
    print(f"Wind Speed      :   {current['wind_speed_10m']}km/h")
    print("-" * wide)