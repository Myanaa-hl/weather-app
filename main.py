import requests


wide = 40
def  weather(weather_hs) :
    
    while True :
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"

        print("=" * wide)
        print(f"{"WEATHER APP":^{wide-2}}")
        print("=" * wide)
        user_input = input("Enter Your City: ")
        print()

        geo_params = {
            "name" : user_input,
            "count" : 1,
            "language" : "en",
            "format" : "json"
        }

        response = requests.get(geo_url, params=geo_params)
        data = response.json()

        if "results" not in data :
            print("City Not Found")
        else :
            location = data["results"][0]
            latitude = location["latitude"]
            longitude = location["longitude"]
            country = location["country"]
            name = location["name"]
            

            weather_url = "https://api.open-meteo.com/v1/forecast"
            weather_params = {
                "latitude": latitude,
                "longitude": longitude,
                "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
            }

            weather_response = requests.get(weather_url, params=weather_params)
            weather_data = weather_response.json()
            current = weather_data["current"]

            print(f"Country         :   {country}")
            print(f"City            :   {name}")
            print(f"Latitude        :   {latitude}")
            print(f"Longitude       :   {longitude}")
            print(f"Temperature     :   {current['temperature_2m']}°C")
            print(f"Humidity        :   {current['relative_humidity_2m']}%")
            print(f"Wind Speed      :   {current['wind_speed_10m']}km/h")
            print("-" * wide)
            
            weather_hs.append({"negara" : country, 
                               "kota" : name,
                               "latitude" : latitude,
                               "longitude" : longitude,
                               "temperature" : current['temperature_2m'],
                               "humidity" : current['relative_humidity_2m'],
                               "wind_speed" : current['wind_speed_10m']})

            user_ask = input("Search Another City (y/n): ").lower().strip()
            if user_ask == "n" :
                break
                

if __name__ == '__main__' :
    weather_hs = []
    weather(weather_hs)       