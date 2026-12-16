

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