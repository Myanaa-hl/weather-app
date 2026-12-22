import time
from API import get_coordinates, get_weather, show_weather
import csv
import unicodedata

#tools
def normalize_text(text) :
    text = unicodedata.normalize("NFKD", text)
    text = "".join(
        char for  char in text if not unicodedata.combining(char)
    )
    
    special_chars = {
        "ø": "o",
        "æ": "ae",
        "å": "a",
        "ß": "ss"
    }
    
    text = "".join(
        special_chars.get(char, char) for char in text
    )
    return text.casefold()

wide = 40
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
        
        times = time.strftime("%d/%m/%Y")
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
                    "humidity" : float(row['humidity']),
                    "wind_speed" : float(row['wind_speed'])
                })
    except FileNotFoundError :
        pass
    return weather_hs
    
#save_load
def weather_save(weather_hs) :
    with open(weather_file, "w", newline="") as file :
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(weather_hs)
        
def history_weather(weather_hs) :
    if not weather_hs :
        print("The data Not Found!")
        return
    
    print("-" * 70)
    print(f"{'HISTORY':^70}")
    print("-" * 70)
    print(f"{'No.':<5} {'Date':<13} {'Country':<20} {'City':<10} {'Temp':>18}")
    print("-" * 70)
    for number, history in enumerate(weather_hs, 1) :
        print(f"{number:<5} {history['date']:<13}{history['country'][:20]:<20} {history['city'][:15]:<15} {history['temperature']:>12,.1f}°C")
    print("-" * 70)

    while True :
        stop = input("(quit for exit): ").lower().strip()
        if stop == "quit" :
            break
        else :
            print("Again!")
            continue
    print()
  
#search  
def search_weather(weather_hs) :
    
    while True :
    
        if not weather_hs :
            print("The Data Not Found")
            return
        finding = input("Find Your City: ").title().strip()
        
        found = False
        
        for search in weather_hs :
            if normalize_text(finding) == normalize_text(search['city']) :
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

#delete
def delete_weather(weather_hs) :
    if not weather_hs :
        print("The Data is Empty")
        return False
        
    user_delete = input("Find The City You Want to Delete: ").strip().title()

    matches = []

    for index, cities in enumerate(weather_hs) :
        if normalize_text(cities['city']) == normalize_text(user_delete) :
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
        print("Please Type a Number")
        return False
    if erase < 1 or erase > len(matches) :
        print("That Number is Not The List")
        return False
    
    sure = input("Are You Sure? [y/n]: ").lower().strip()
    if sure != "y" :
        print("Delete Cancelled")
        return False
    print()
    weather_hs.pop(matches[erase - 1])
    print("Delete Success")
    return True

#update
def update_weather(weather_hs) :
    if not weather_hs :
        print("The Data is Empty")
        return False
    
    user_update = input("Find The City You Want to Update: ").strip().title()

    update = []

    for index, land in enumerate(weather_hs) :
            if normalize_text(land['city']) == normalize_text(user_update) :
                update.append(index)
    
    if not update :
        print("The City Not Found")
        return False
    
    print("-" * 50)
    for number,index in enumerate(update, 1) :
        upgrade = weather_hs[index]
        print(f"{number}. {upgrade['date']:<10} {upgrade['city']:>18} {upgrade['temperature']:>15}°C")
        print("-" * 50)
        
    try :
        updates = int(input("Which Temperature Do You Want to Update(Number): "))
    except ValueError :
        print("Please Type a Number")
        return False
    if updates < 1 or updates > len(update) :
        print("That Number is Not The List")
        return False
    
    try :
        new_temperature = float(input("Enter New Temperature: "))
    except ValueError :
        print("Please Type a Number")
        return False
    
    ask_again = input("Are Your Sure?? [y/n]: ").lower().strip()
    if ask_again != "y" :
        print("Update Cancelled")
        return False
    
    weather_hs[update[updates-1]]['temperature'] = new_temperature
    print("Update Success")
    return True
    
def comparing() :  
    
    while True :
    
        while True :
            print("=" * wide)
            print(f"{'WEATHER COMPARE 1':^{wide}}")
            print("=" * wide)
            user_input = input("City 1: ").strip().title()
            if not user_input :
                print("City Cannot Be Empty!")
                continue
            times = time.strftime("%d/%m/%Y")
            print(times)
            place = get_coordinates(user_input)
            city1 = place['name']
            if  place is None:
                print("City Not Found")
                continue
            weather_data = get_weather(place['latitude'],place['longitude'])
            if weather_data is None :
                print("The Data Not Found")
                continue
            show_weather(place, weather_data['current'])
            city1 = place['name']
            break
            
        while True :
            print("=" * wide)
            print(f"{'WEATHER COMPARE 2':^{wide}}")
            print("=" * wide)
            user_input = input("City 2: ").strip().title()
            if not user_input :
                print("City Cannot Be Empty!")
                continue
            times = time.strftime("%d/%m/%Y")
            print(times)
            place = get_coordinates(user_input)
        
            if  place is None:
                print("City Not Found")
                continue
            
            weather_data1 = get_weather(place['latitude'],place['longitude'])
            if weather_data1 is None :
                print("The Data Not Found")
                continue
            show_weather(place, weather_data1['current'])
            city2 = place['name']
            break
        
        humidity1 = weather_data['current']['relative_humidity_2m']
        humidity2 = weather_data1['current']['relative_humidity_2m']    
        wind1 = weather_data['current']['wind_speed_10m']
        wind2 = weather_data1['current']['wind_speed_10m']    
        temp1 = weather_data['current']['temperature_2m']
        temp2 = weather_data1['current']['temperature_2m']
    
        if city1 == city2 :
            print("The City is The Same")
            continue
        elif city2 == city1 :
            print("The City is The Same")
            continue
        else :    
            print("=" * wide)
            print(f"{'COMPARISON':^{wide}}")
            print("=" * wide)
            print(f"{'Criteria':<5} {city1[:15]:>15} {city2[:15]:>15}")
            print(f"{'Temperature'[:10]:<10} {temp1:>12.1f}°C {temp2:>12.1f}°C")
            print(f"{'Humidity'[:10]:<10} {humidity1:>13.1f}% {humidity2:>13.1f}%")
            print(f"{'Wind_Speed'[:10]:<10} {wind1:>10.1f}km/h {wind2:>10.1f}km/h")
            print("-" * wide)
            if temp1 > temp2 :
                print(f" {city1} is Hotter Than {city2} ")
            elif temp1 < temp2 :
                print(f" {city2} is Hotter Than {city1} ")
            else :
                print("Both Have The Same Temperature")
            print("-" * wide)
            if humidity1 > humidity2 :
                print(f" {city1} is More Humid Than {city2} ")
            elif humidity1 < humidity2 :
                print(f" {city2} is More Humid Than {city1} ")
            else :
                print("Both Have The Same Humidity")
            print("-" * wide)
            if wind1 > wind2 :
                print(f" {city1} is More Windy Than {city2} ")
            elif wind1 < wind2 :
                print(f" {city2} is More Windy Than {city1} ")
            else :
                print("Both Have The Same Wind Speed")
            print("=" * wide)    

        while True :
            repeat = input("Again?? [y/n] : ").lower().strip()
            if repeat == "y" :
                break
            elif repeat == "n" :
                return
            else :
                print("[y/n]!!")
                continue
            