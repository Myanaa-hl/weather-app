
wide = 60
#weather_stats
def weather_stats(weather_hs) :
          
    country_stats = {}
    country_count = {}
    if len(weather_hs) == 0 :
        print("The Data Not Found")
        return False
    
    maxi = {}
    minim = {}
    for weat in weather_hs :
        land = weat['country'] 
        temp = weat['temperature']
        maxi[land] = max(maxi.get(land, temp), temp)
        minim[land] = min(minim.get(land, temp), temp)
        country_stats[land] = country_stats.get(land, 0) + temp
        country_count[land] = country_count.get(land, 0) + 1

    print("=" * wide)
    print(f"{'WEATHER STATISTIC':^{wide}}")
    print("=" * wide)
    print(f"{'Country':<20} {'Records':>5} {'Avg':>8} {'Max':>8} {'Min':>10}")
    print("-" * wide)
    
    for land in country_stats :
        average_country = country_stats[land] / country_count[land]
        print(f"{land[:20]:<20} {country_count[land]:>5} {average_country:>8,.2f}°C {maxi[land]:>8,.2f}°C {minim[land]:>9,.2f}°C ")
    print("=" * wide) 
    
    while True :
        user_choice = input("(quit for exit): ").lower().strip()
        if user_choice == "quit" :
            break
        else :
            print("Again!")
            continue
    print()

#overall_stats
def ovr_stats(weather_hs) :
    lenght = 40

    if len(weather_hs) == 0 :
        print("The Data Not Found")
    
    total_temp = 0
    total_ovr = 0
    country_ovr = ""
    max_weather = float("-inf")
    min_weather = float("inf")
    print("=" * lenght)
    print(f"{'OVERALL STATISTIC':^{lenght}}")
    print("=" * lenght)
    for overall in weather_hs :
       total_ovr += 1
       total_temp += overall['temperature']
       if overall['temperature'] > max_weather :
           max_weather = overall['temperature']
           country_ovr = overall['country']
       if overall['temperature'] < min_weather :
           min_weather = overall['temperature']
    avg_overall = total_temp / total_ovr
    print(f"Total Records {total_ovr:>19} Search")
    print(f"Total Temperature Overall {total_temp:>12,.2f}°C")
    print(f"Overall Maximum Weather {max_weather:>14,.2f}°C")
    print(f"Overall Minimum Weather {min_weather:>14,.2f}°C")
    print(f"Average Overall {avg_overall:>24,.2f}")
    print("-" * lenght)
    print(f"The Most Hottest Country is {country_ovr:>12}")
    print(f"Indonesia's Weather {max_weather:>18,.2f}°C")
    print("=" * lenght)
    
    while True :
        user_choice = input("(quit for exit): ").lower().strip()
        if user_choice == "quit" :
            break
        else :
            print("Again!")
            continue
    print()

#statistic by cities
def cities_stats (weather_hs) :
    
    city_stats = {}
    city_count = {}
    if len(weather_hs) == 0 :
        print("The Data Not Found")
        return False
        
    city_maxi = {}
    city_minim = {}
    for ct in weather_hs :
        city = ct['city'] 
        temp = ct['temperature']
        city_maxi[city] = max(city_maxi.get(city, temp), temp)
        city_minim[city] = min(city_minim.get(city, temp), temp)
        city_stats[city] = city_stats.get(city, 0) + temp
        city_count[city] = city_count.get(city, 0) + 1
        
    print("=" * wide)
    print(f"{'CITIES STATISTIC':^{wide}}")
    print("=" * wide)
    print(f"{'City':<20} {'Records':>5} {'Avg':>8} {'Max':>8} {'Min':>10}")
    print("-" * wide)
    
    for city in city_stats :
        average_cities = city_stats[city] / city_count[city]
        print(f"{city[:20]:<20} {city_count[city]:>5} {average_cities:>8,.2f}°C {city_maxi[city]:>8,.2f}°C {city_minim[city]:>9,.2f}°C ")
    print("=" * wide) 
    
    while True :
        user_choice = input("(quit for exit): ").lower().strip()
        if user_choice == "quit" :
            break
        else :
            print("Again!")
            continue
    print()

#Statistic by date 
def date_stats(weather_hs) :
    
    wides = 40 
    
    date_stats = {}
    date_count = {}
    if len(weather_hs) == 0 :
        print("The Data Not Found")
        return False
        
    for dt in weather_hs :
        date = dt['date'] 
        temp = dt['temperature']
        date_stats[date] = date_stats.get(date, 0) + temp
        date_count[date] = date_count.get(date, 0) + 1
        
    print("=" * wides)
    print(f"{'DATE STATISTIC':^{wides}}")
    print("=" * wides)
    print(f"{'Date':<10} {'Records':>12} {'Avg':>15}")
    print("-" * wides)
    
    for date in date_stats :
        average_date = date_stats[date] / date_count[date]
        print(f"{date:<10} {date_count[date]:>10} {average_date:>16,.2f}°C")
    print("=" * wides) 
    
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
    print(f"{'WEATHER CLASSIFICATION':^{wd}}")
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
    print(f"{'WEATHER CLASSIFICATION':^{wd}}")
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
  


    
def overall_classification(weather_hs) :
    wd = 40
    if len(weather_hs) == 0 :
        print("The Data Not Found")
        
    city_max = {}
    count_max = {}
    city_average = {}

    print("=" * wd)
    print(f"{' HOT TO COLD':^{wd}}")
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