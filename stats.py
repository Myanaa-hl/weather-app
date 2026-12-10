
wide = 60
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
    print(f"The Most Hottest Country is {country_ovr} {max_weather}°C")
    print("=" * lenght)
    
def city_stats (weather_hs) :
    
    city_stats = {}
    city_count = {}
    if len(weather_hs) == 0 :
        print("The Data Not Found")
        return False
        
    city_maxi = {}
    city_minim = {}
    for ct in weather_hs :
        land = ct['city'] 
        temp = ct['temperature']
        city_maxi[land] = max(city_maxi.get(land, temp), temp)
        city_minim[land] = min(city_minim.get(land, temp), temp)
        city_stats[land] = city_stats.get(land, 0) + temp
        city_count[land] = city_count.get(land, 0) + 1
        
    print("=" * wide)
    print(f"{'WEATHER STATISTIC':^{wide}}")
    print("=" * wide)
    print(f"{'City':<20} {'Records':>5} {'Avg':>8} {'Max':>8} {'Min':>10}")
    print("-" * wide)
    
    for land in city_stats :
        average = city_stats[land] / city_count[land]
        print(f"{land:<20} {city_count[land]:>5} {average:>8,.2f}°C {city_maxi[land]:>8,.2f}°C {city_minim[land]:>9,.2f}°C ")
    print("=" * wide) 