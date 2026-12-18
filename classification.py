import unicodedata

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



def overall_classification(weather_hs) :
    wd = 40
    if len(weather_hs) == 0 :
        print("The Data Not Found")
        
    city_max = {}
    count_max = {}
    city_average = {}

    print("=" * wd)
    print(f"{'OVERALL':^{wd}}")
    print("=" * wd)
    print(f"{'No':<5} {'City':<12} {'Records':>8} {'Avg':>12}")
    print("-" * wd)
   
    for hottest in weather_hs :
        cts = hottest['city']
        cts_temp = hottest['temperature']
        city_max[cts] = city_max.get(cts, 0) + cts_temp
        count_max[cts] = count_max.get(cts, 0) + 1
        
    for cts in city_max : 
        average_hot = city_max[cts] / count_max[cts]
        city_average[cts] = average_hot
    
    hot = sorted(city_average.items(), key=lambda item : item[1], reverse=True)
    
    for number ,(city, avg) in enumerate(hot, 1):
        print(f"{number:<5} {city[:12]:<12} {count_max[city]:>6} {avg:>12,.2f}°C")
    print("=" * wd)

    while True :
        user_choice = input("(quit for exit): ").lower().strip()
        if user_choice == "quit" :
            break
        else :
            print("Again!")
            continue
    print()
    
def cold_class(weather_hs) :
    wd = 50
    if len(weather_hs) == 0 :
        print("Data Not Found")
        return False
    
    city_weather = {}
    city_ct = {}
            
    for ct in weather_hs :
        city = ct['city'] 
        temp = ct['temperature']
        city_weather[city] = city_weather.get(city, 0) + temp
        city_ct[city] = city_ct.get(city, 0) + 1
            
    print("=" * wd)
    print(f"{'WEATHER CLASSIFICATION (COLD)':^{wd}}")
    print("=" * wd)
    print(f"{'City':<15}{'Records':<10}  {'Avg':>5} {'Class':>17}")
    print("-" * wd)
    
    for city in city_weather :
        average = city_weather[city] / city_ct[city]
        if average < 10 :
            category = ("Cold")
            print(f"{city[:15]:<15} {city_ct[city]:<10} {average:>5,.2f}°C {category:>15}") 
    print("=" * wd) 

    while True :
        user_choice = input("(quit for exit): ").lower().strip()
        if user_choice == "quit" :
            break
        else :
            print("Again!")
            continue
print()

def moderate_class(weather_hs) :
    wd = 50
    if len(weather_hs) == 0 :
        print("Data Not Found")
        return False
    
    city_weather = {}
    city_ct = {}
            
    for ct in weather_hs :
        city = ct['city'] 
        temp = ct['temperature']
        city_weather[city] = city_weather.get(city, 0) + temp
        city_ct[city] = city_ct.get(city, 0) + 1
            
    print("=" * wd)
    print(f"{'WEATHER CLASSIFICATION (MODERATE)':^{wd}}")
    print("=" * wd)
    print(f"{'City':<15}{'Records':<10}  {'Avg':>5} {'Class':>17}")
    print("-" * wd)
    
    for city in city_weather :
        average = city_weather[city] / city_ct[city]    
        if average < 25 : 
            category = ("Moderate")
            print(f"{city[:15]:<15} {city_ct[city]:<10} {average:>5,.2f}°C {category:>15}") 
    print("=" * wd) 

    while True :
        user_choice = input("(quit for exit): ").lower().strip()
        if user_choice == "quit" :
            break
        else :
            print("Again!")
            continue
print()        
  
def hottest_class(weather_hs) :
    wd = 50
    if len(weather_hs) == 0 :
        print("Data Not Found")
        return False
    
    city_weather = {}
    city_ct = {}
            
    for ct in weather_hs :
        city = ct['city'] 
        temp = ct['temperature']
        city_weather[city] = city_weather.get(city, 0) + temp
        city_ct[city] = city_ct.get(city, 0) + 1
            
    print("=" * wd)
    print(f"{'WEATHER CLASSIFICATION(HOT)':^{wd}}")
    print("=" * wd)
    print(f"{'City':<15}{'Records':<10}  {'Avg':>5} {'Class':>17}")
    print("-" * wd)
    
    for city in city_weather :
        average = city_weather[city] / city_ct[city]    
        if average >= 25 : 
            category = ("Hot")
            print(f"{city[:15]:<15} {city_ct[city]:<10} {average:>5,.2f}°C {category:>15}") 
    print("=" * wd) 

    while True :
        user_choice = input("(quit for exit): ").lower().strip()
        if user_choice == "quit" :
            break
        else :
            print("Again!")
            continue
print() 

def most_search(weather_hs) :
    wd = 40
    
    if len(weather_hs) == 0 :
        print("The Data Not Found")
        return False
    
    class_type = {}
    most_class = float("-inf")
    
    for classif in weather_hs :
        search = classif['country'], classif['city']
        class_type[search] = class_type.get(search, 0) + 1
        if class_type[search] > most_class :
            most_class = class_type[search]
            most_date = classif['date']
            most_country = classif['country']
            most_city = classif['city']
            most_latitude = float(classif['latitude'])
            most_longitude = float(classif['longitude'])
            most_temp = float(classif['temperature'])
            most_humidity = float(classif['humidity'])
            most_windy = float(classif['wind_speed'])
    
    classific = sorted(class_type.items(), key=lambda item: item[1], reverse=True)
    
    print("=" * wd)
    print(f"{'MOST SEARCHING CITY':^{wd}}")
    print("=" * wd)
    print(f"{'No':<5} {'Country':<15} {'City':<10} {'Search':>7}")
    print("-" * wd)
    for number, ((country, city), frequency) in enumerate(classific[:5], 1) :
        print(f"{number:<5} {country[:15]:<15} {city[:10]:<10} {frequency:>6}x")

    print("-" * wd)
    print(f"{most_date}")
    print(f"Search          :   {most_class}x")
    print(f"Country         :   {most_country}")
    print(f"City            :   {most_city}")
    print(f"Latitude        :   {most_latitude}")
    print(f"Longitude       :   {most_longitude}")
    print(f"Temperature     :   {most_temp}°C")
    print(f"Humidity        :   {most_humidity}%")
    print(f"Wind_speed      :   {most_windy}km/h")
    print("=" * wd)

def comparing(weather_hs) :
    if len(weather_hs) == 0 :
        print("The Data Not Found")
        return
    
    while True :
        
        user_compare = input("City: ").strip().title()
        user_1compare = input("City: ").strip().title()
        
        found = False
        
        for compare in weather_hs :
            if normalize_text(user_compare) == normalize_text(compare['city']) :
                found = True
                print(compare['date'])
                print(f"Country         :   {compare['country']}")
                print(f"City            :   {compare['city']}")
                print(f"Latitude        :   {compare['latitude']}")
                print(f"Longitude       :   {compare['longitude']}")
                print(f"Temperature     :   {compare['temperature']}")
                print(f"Humidity        :   {compare['humidity']}")
                print(f"Wind_Speed      :   {compare['wind_speed']}")
        if not found :
            print("The City Not Found")
        
        for compare1 in weather_hs :
            if normalize_text(compare1['city']) == normalize_text(user_1compare) :
                print(compare1['date'])
                print(f"Country         :   {compare1['country']}")
                print(f"City            :   {compare1['city']}")
                print(f"Latitude        :   {compare1['latitude']}")
                print(f"Longitude       :   {compare1['longitude']}")
                print(f"Temperature     :   {compare1['temperature']}")
                print(f"Humidity        :   {compare1['humidity']}")
                print(f"Wind_Speed      :   {compare1['wind_speed']}")
                found = True
        if not found :
            print("The City Not Found")
            
        