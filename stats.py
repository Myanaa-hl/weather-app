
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
    
    total_ovr = 0
    max_weather = 0
    print("=" * lenght)
    print(f"{'OVERALL STATISTIC':^{lenght}}")
    print("=" * lenght)
    for overall in weather_hs :
       total_ovr += 1
       maxim =max_weather + overall['temperature']
       
    print(f"Total Records {total_ovr:>20} Search")
    print(f"Overall Maximum Weather {maxim:>18,.2f}°C")
    