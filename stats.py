import matplotlib.pyplot as plt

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
    print(f"{'COUNTRIES STATISTIC':^{wide}}")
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
        return False

    total_temp = 0
    total_ovr = 0
    total_wind = 0
    total_humid = 0
    #temp
    country_ovr = ""
    min_ovr = ""
    max_wind = float("-inf")
    min_wind = float("inf")
    #windy
    wind_name = ""
    wind_miname = ""
    max_weather = float("-inf")
    min_weather = float("inf")
    #humid
    min_humid_name = ""
    max_humid_name = ""
    max_humid = float("-inf")
    min_humid = float("inf")
    print("=" * lenght)
    print(f"{'OVERALL STATISTIC':^{lenght}}")
    print("=" * lenght)
    for overall in weather_hs :
       total_ovr += 1
       total_temp += overall['temperature']
       total_wind += overall['wind_speed']
       total_humid += overall['humidity']
       
       if overall['temperature'] > max_weather :
           max_weather = overall['temperature']
           country_ovr = overall['country']
       if overall['temperature'] < min_weather :
           min_weather = overall['temperature']
           min_ovr = overall['country']
       if overall['wind_speed'] > max_wind :
           max_wind = overall['wind_speed']
           wind_name = overall['country']
       if overall['wind_speed'] < min_wind :
           min_wind = overall['wind_speed']
           wind_miname = overall['country']
       if overall['humidity'] > max_humid :
           max_humid = overall['humidity']
           max_humid_name = overall['country']
       if overall['humidity'] < min_humid :
           min_humid = overall['humidity']
           min_humid_name = overall['country']
    
    avg_humid = total_humid / total_ovr
    avg_overall = total_temp / total_ovr
    avg_wind = total_wind / total_ovr
    
    print("Temperature :")
    print(f"Total Records {total_ovr:>19} Search")
    print(f"Total Temperature Overall {total_temp:>12,.2f}°C")
    print(f"Overall Maximum Weather {max_weather:>14,.2f}°C")
    print(f"Overall Minimum Weather {min_weather:>14,.2f}°C")
    print(f"Average Overall {avg_overall:>22,.2f}°C")
    print("-" * 25)
    print(f"The Most Hottest Country is {country_ovr:>12}")
    label = f"{country_ovr[:20]}'s Weather"
    print(f"{label:<30}{max_weather:>8,.2f}°C")
    print("-" * 25)
    label = f"{min_ovr[:20]}'s Weather"
    print(f"The Most Coldest Country is {min_ovr:>12}")
    print(f"{label:<30}{min_weather:>8,.2f}°C")
    print("-" * lenght)
    print("Wind Speed :")
    print(f"Overall Maximum Wind Speed {max_wind:>9}km/h")
    print(f"Overall Minimum Wind Speed {min_wind:>9}km/h")
    print(f"Average Overall Wind Speed {avg_wind:>9,.2f}km/h")
    print("-" * 25)
    label = f"{wind_name[:18]}'s Wind Speed"
    print(f"The Most Windy Country is {wind_name:>14}")
    print(f"{label:<30}{max_wind:>6}km/h")
    print("-" * 25)
    print(f"The Less Windy Country is {wind_miname:>14}")
    label = f"{wind_miname[:18]}'s Wind Speed"
    print(f"{label:<30}{min_wind:>6}km/h")
    print("-" * lenght)
    print("Humidity :")
    print(f"Overall Maximum Humidity {max_humid:>14,.0f}%")
    print(f"Overall Minimum Humidity {min_humid:>14,.0f}%")
    print(f"Average Overall Humidity {avg_humid:>14,.0f}%")
    print("-" * 25)
    print(f"The Most Humid Country is {max_humid_name:>14}")
    label = f"{max_humid_name[:19]}'s Humidity"
    print(f"{label:<30}{max_humid:>9,.0f}%")
    print("-" * 25)
    print(f"The Less Humid Country is {min_humid_name:>14}")
    label = f"{min_humid_name[:19]}'s Humidity"
    print(f"{label:<30}{min_humid:>9,.0f}%")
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
    date_avg = []
    date_cart = []
    date_temp = []
    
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
        date_cart.append(date)
        date_avg.append(date_count[date])
        date_temp.append(average_date)
        
    print("=" * wides) 
    
    while True :
        
        date_user = input("Do You Want to See The Chart?? [y/n]: ").lower().strip()
        if date_user == "y" :
            
            plt.figure(figsize=(max(8, len(date_cart) * 0.33), 5))
            plt.plot(date_cart, date_avg , marker="o", color="black")
            for x, y in zip(date_cart, date_avg) :
                plt.annotate(
                    f"{y:,.0f}",
                    (x,y),
                    textcoords="offset points",
                    xytext=(4,10),
                    ha="center",
                    fontsize=9,
                    color="darkblue"
                )
            plt.margins(y=0.15)
            plt.ylabel("History Search")
            plt.title("Dates")
            plt.yticks(range(1, max(date_avg) + 3, 2))
            plt.ylim(0, max(date_avg)+ 3)
            plt.xticks(rotation=45)
            plt.grid(axis="x", linestyle="--", color="grey" ,alpha=0.5)
            plt.grid(axis="y", linestyle="--", color="grey" ,alpha=0.5)
            plt.tight_layout()
            plt.savefig("Dates Chart.png", dpi =120)
            plt.show()  
            break
        elif date_user == "n" :
            break
        else :
            print("Again [y/n]!!")
            continue
            
    while True  :
        
        userc_temp = input("Do You Want to See the Temperature Chart?? [y/n]: ")
        if userc_temp == "y" :
            
            plt.figure(figsize=(max(8, len(date_cart) * 0.33), 5))
            plt.plot(date_cart, date_temp, marker="o", color="black")  
            for x, y in zip(date_cart, date_temp) :
                plt.annotate(
                    f"{y:,.0f}",
                    (x,y),
                    textcoords="offset points",
                    xytext=(-2,10),
                    ha="center",
                    fontsize=9,
                    color="darkblue")            
                       
            plt.margins(y=0.15)
            plt.ylabel("Temperature")
            plt.title("Temperature Dates")
            plt.xticks(rotation=45)
            plt.grid(axis="x", linestyle="--", color="grey" ,alpha=0.5)
            plt.grid(axis="y", linestyle="--", color="grey" ,alpha=0.5)
            
            plt.tight_layout()
            plt.savefig("Temperature Dates Chart.png", dpi =120)
            plt.show()  
            break   
        elif userc_temp == "n" :
            break
        else :
            print("Again [y/n]!!")
            continue     
          
        
    
print()
