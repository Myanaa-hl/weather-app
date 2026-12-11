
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
        average = country_stats[land] / country_count[land]
        print(f"{land:<20} {country_count[land]:>5} {average:>8,.2f}°C {maxi[land]:>8,.2f}°C {minim[land]:>9,.2f}°C ")
    print("=" * wide) 
    
    while True :
        quit = input("(quit for exit): ").lower().strip()
        if quit == "quit" :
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
        average = city_stats[city] / city_count[city]
        print(f"{city:<20} {city_count[city]:>5} {average:>8,.2f}°C {city_maxi[city]:>8,.2f}°C {city_minim[city]:>9,.2f}°C ")
    print("=" * wide) 

#Statistic by date 
def date_stats(weather_hs) :
    
    wides = 40 
    
    date_stats = {}
    date_count = {}
    if len(weather_hs) == 0 :
        print("The Data Not Found")
        return False
        
    date_maxi = {}
    date_minim = {}
    for dt in weather_hs :
        date = dt['date'] 
        temp = dt['temperature']
        date_maxi[date] = max(date_maxi.get(date, temp), temp)
        date_minim[date] = min(date_minim.get(date, temp), temp)
        date_stats[date] = date_stats.get(date, 0) + temp
        date_count[date] = date_count.get(date, 0) + 1
        
    print("=" * wides)
    print(f"{'DATE STATISTIC':^{wides}}")
    print("=" * wides)
    print(f"{'Date':<10} {'Records':>12} {'Avg':>15}")
    print("-" * wides)
    
    for date in date_stats :
        average = date_stats[date] / date_count[date]
        print(f"{date:<10} {date_count[date]:>10} {average:>16,.2f}°C")
    print("=" * wides) 
    
def temperature_class(weather_hs) :
    if len(weather_hs) == 0 :
        print("Data Not Found")
        return False
    
    temper_class = {}
    cold_weather = 0
    hot_country = ""
    total_weather = 0
    total_numb = 0
    for temper in weather_hs :
        total_weather += temper['temperature']
        total_numb += 1
        if temper['temperature'] > 24 :
            hot_weather = temper['temperature']
            hot_country = temper['city']
            avg_weather = total_weather / total_numb
            print(f"{hot_country} = {hot_weather}")