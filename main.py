from stats import weather_stats, ovr_stats, cities_stats, date_stats
from weathers import weather, weather_load, weather_save, history_weather, search_weather, delete_weather, update_weather

wide = 40
if __name__ == '__main__' :
    weather_hs = weather_load()
    
    print("=" * wide)
    print(f"{'WEATHER APP':^{wide}}")
    print("=" * wide)
    
    while True :
        print("1. Find The Data")
        print("2. Your History")
        print("3. Search")
        print("4. Delete")
        print("5. Update (Opsional)")
        print("6. Weather Statistic")
        print("7. Overall Statistic")
        print("8. City Statistic")
        print("9. Date Statistic")
        print()
        user = input("Use Number: ")
        
        if user == "1" :
            weather(weather_hs)      
            weather_save(weather_hs)
        elif user == "2" :
            history_weather(weather_hs)
        elif user == "3" :
            search_weather(weather_hs)
        elif user == "4" :
            delete_weather(weather_hs)
            weather_save(weather_hs)
        elif user == "5":
            update_weather(weather_hs)
            weather_save(weather_hs)
        elif user == "6" :
            weather_stats(weather_hs)
        elif user == "7" :
            ovr_stats(weather_hs)
        elif user == "8" :
            cities_stats(weather_hs)
        elif user == "9" :
            date_stats(weather_hs)
        else :
            print("The Input Not Match!")
            continue