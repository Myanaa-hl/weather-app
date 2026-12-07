
wide = 40
def weather_stats(weather_hs, country_stats) :
        
    if len(weather_hs) == 0 :
        print("The Data Not Found")
        return False
    
    for weat in weather_hs :
        land = weat['country'] 
        temp = weat['temperature']
        average = float(sum(temp)) / len(temp)
        country_stats[land] = country_stats.get(land, 0) + average
        
    print(country_stats)
