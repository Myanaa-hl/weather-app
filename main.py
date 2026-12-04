import requests
import time
import csv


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

#main 
def  weather(weather_hs) :
    
    while True :

        print("=" * wide)
        print(f"{'WEATHER APP':^{wide}}")
        print("=" * wide)
        user_input = input("Enter Your City: ").strip().title()
        print()
        if not user_input :
            print("City Cannot Be Empty!")
            continue
        
        times = time.strftime("%Y-%m-%d")
        print(times)
        place = get_coordinates(user_input)
        if  place is None:
            print("City Not Found")
            continue
        
        weather_data = get_weather(place['latitude'],place['longitude'])
        if weather_data is None :
            print("The Data Not Found")
            continue
            
        
        show_weather(place, weather_data['current'])
        current = weather_data['current']
            
        weather_hs.append({"date" : times,
                            "country" : place.get('country', '-'), 
                            "city" : place['name'],
                            "latitude" : place['latitude'],
                            "longitude" : place['longitude'],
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

weather_file = "weather_log.csv"
fields = ["date", "country", "city", "latitude", "longitude", "temperature","humidity", "wind_speed"] 
def weather_load() :
    weather_hs = []
    
    try :
        with open(weather_file, "r", newline="") as file :
            for row in csv.DictReader(file) :
                weather_hs.append({
                    "date" : row['date'],
                    "country" : row['country'],
                    "city" : row['city'],
                    "latitude" : float(row['latitude']),
                    "longitude" : float(row['longitude']),
                    "temperature" : float(row['temperature']),
                    "humidity" : int(row['humidity']),
                    "wind_speed" : float(row['wind_speed'])
                })
    except FileNotFoundError :
        pass
    return weather_hs
    
def weather_save(weather_hs) :
    with open(weather_file, "w", newline="") as file :
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(weather_hs)
        
def history_weather(weather_hs) :
    if not weather_hs :
        print("The data Not Found!")
        return
    
    print("-" * 65)
    print(f"{'HISTORY':^65}")
    print("-" * 65)
    print(f"{'No.':<5} {'Date':<13} {'Country':<18} {'City':<17} {'Temp':>8}")
    print("-" * 65)
    for number, history in enumerate(weather_hs, 1) :
        print(f"{number:<5} {history['date']:<13} {history['country']:<18} {history['city']:<17} {history['temperature']:>6,.1f}°C")
    print("-" * 65)

    while True :
        stop = input("(quit for exit): ").lower().strip()
        if stop == "quit" :
            break
        else :
            print("Again!")
            continue
    print()
    
def search_weather(weather_hs) :
    
    while True :
    
        if not weather_hs :
            print("The Data Not Found")
            return
        finding = input("Find Your City: ").title()
        
        found = False
        
        for search in weather_hs :
            if finding == search['city'] :
                print("-" * wide)
                print(f"{search['date']}")
                print(f"Country        :   {search['country']}")
                print(f"City           :   {search['city']}")
                print(f"Latitude       :   {search['latitude']}")
                print(f"Longitude      :   {search['longitude']}")
                print(f"Temperature    :   {search['temperature']}°C")
                print(f"Humidity       :   {search['humidity']}%")
                print(f"Wind Speed     :   {search['wind_speed']}km/h")
                print("-" * wide)
                
                found = True
        
        if not found :
            print("The City Not Found")
            
        while True :
            user_ask = input("Search Another City (y/n): ").lower().strip()
            if user_ask == "y" :
                break
            elif user_ask == "n" :
                return
            else :
                print("the option (y/n)!")
                
def delete_weather(weather_hs) :
    if not weather_hs :
        print("The Data is Empty")
        return False
        
    user_delete = input("Find The City You Want to Delete: ").strip().title()

    matches = []

    for index, cities in enumerate(weather_hs) :
        if cities['city'] == user_delete :
            matches.append(index)
        
    if not matches :
        print("The City Not Found")
        return False
        
    print("-" * 50)
    for number,index in enumerate(matches, 1) :
        read = weather_hs[index]
        print(f"{number}. {read['date']:<10} {read['city']:>18} {read['temperature']:>15}°C")
    print("-" * 50)
    try :
        erase = int(input("Which One Do You Want to Delete(Number): "))
    except ValueError :
        print("Please Type A Number")
        return False
    if erase < 1 or erase > len(matches) :
        print("That Number is Not The List")
        return False
    
    sure = input("Are You Sure? [y/n]").lower().strip()
    if sure != "y" :
        print("Delete Cancelled")
        return False
    
    weather_hs.pop(matches[erase - 1])
    print("Delete Success")
    return True
        
        
if __name__ == '__main__' :
    weather_hs = weather_load()
    
    print("=" * wide)
    print(f"{'WEATHER APP':^{wide}}")
    print("=" * wide)
    
    while True :
        print("1. Find The Data")
        print("2. Your History")
        print("3. Search")
        print("4. Delete")
        print()
        user = input("Use Number: ")
        
        if user == "1" :
            weather(weather_hs)       
            weather_save(weather_hs)
        elif user == "2" :
            history_weather(weather_hs)
        elif user == "3" :
            search_weather(weather_hs)
        elif user == "4" :
            delete_weather(weather_hs)
            weather_save(weather_hs)
        else :
            print("The Input Not Match!")
            continue