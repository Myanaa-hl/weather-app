import requests


wide = 40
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
        if data is None :
            return None
        return data
    except requests.exceptions.RequestException as e : 
        print(f"API ERROR {e}")
        return None
    except ValueError :
        print("Invalid JSON")
        return None

def  weather(weather_hs) :
    
    while True :

        print("=" * wide)
        print(f"{'WEATHER APP':^{wide}}")
        print("=" * wide)
        user_input = input("Enter Your City: ").strip()
        print()
        if not user_input :
            print("City Cannot Be Empty!")
            continue

        place = get_coordinates(user_input)

        if  place is None:
            print("City Not Found")
            continue
        else :
            location = place["results"][0]
            latitude = location["latitude"]
            longitude = location["longitude"]
            country = location.get("country","-")
            name = location["name"]
            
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
                if weather_data is None or "current" not in weather_data :
                    print("The Data is Not Available")
                    continue
                current = weather_data["current"]
            except requests.exceptions.RequestException as e :
                print(f"API ERROR {e}")
                continue
            
            print(f"Country         :   {country}")
            print(f"City            :   {name}")
            print(f"Latitude        :   {latitude}")
            print(f"Longitude       :   {longitude}")
            print(f"Temperature     :   {current['temperature_2m']}°C")
            print(f"Humidity        :   {current['relative_humidity_2m']}%")
            print(f"Wind Speed      :   {current['wind_speed_10m']}km/h")
            print("-" * wide)
            
            weather_hs.append({"country" : country, 
                               "city" : name,
                               "latitude" : latitude,
                               "longitude" : longitude,
                               "temperature" : current['temperature_2m'],
                               "humidity" : current['relative_humidity_2m'],
                               "wind_speed" : current['wind_speed_10m']})

            while True :
                user_ask = input("Search Another City (y/n): ").lower().strip()
                if user_ask == "y" :
                    break
                elif user_ask == "n" :
                    return
                else :
                    print("the option (y/n)!")
                    
if __name__ == '__main__' :
    weather_hs = []
    weather(weather_hs)       