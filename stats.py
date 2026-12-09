
wide = 53
def weather_stats(weather_hs, country_stats, country_count) :
        
    if len(weather_hs) == 0 :
        print("The Data Not Found")
        return False
    
    for weat in weather_hs :
        land = weat['country'] 
        temp = weat['temperature']

        numb = 1
        country_stats[land] = country_stats.get(land, 0) + temp
        country_count[land] = country_count.get(land, 0) + numb
        
    print("=" * wide)
    print(f"{'WEATHER STATISTIC':^{wide}}")
    print("=" * wide)
    print(f"{'Country':<15} {'Records':>22} {'Avg':>14}")
    print("-" * wide)
    for land in country_stats :
        average = country_stats[land] / country_count[land]
        print(f"{land:<20} {country_count[land]:>15} {average:>16,.2f} ")
    print("=" * wide) 
    
    while True :
        quit = input("(quit for exit): ").lower().strip()
        if quit == "quit" :
            break
        else :
            print("Again!")
            continue
    print()