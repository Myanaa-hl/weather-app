from stats import weather_stats, ovr_stats, cities_stats, date_stats, temperature_class, hottest_cities
from weathers import weather, weather_load, weather_save, history_weather, search_weather, delete_weather, update_weather

wide = 40
def main() :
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
        print("6. Statistic")
        print("7. Temperature Classification")
        print("8. Cities Classification")
        
        print()
        user = input("Use Number: ").strip()
        
        if user == "1" :
            weather(weather_hs)      
            weather_save(weather_hs)
        elif user == "2" :
            history_weather(weather_hs)
        elif user == "3" :
            search_weather(weather_hs)
        elif user == "4" :
            if delete_weather(weather_hs) :
                weather_save(weather_hs)
        elif user == "5":
            update_weather(weather_hs)
            weather_save(weather_hs)
        elif user == "6" :
            print()
            print("=" * wide)
            print(f"{'STATISTIC':^{wide}}")
            print("=" * wide)
            while True :
                print("1. Overall Statistic")
                print("2. Weather Statistic")
                print("3. City Statistic")
                print("4. Date Statistic")
                print("5. Quit")
                print()
                weather_input = input("Use Number: ")
                
                if weather_input == "1" :
                    ovr_stats(weather_hs)
                elif weather_input == "2" :
                     weather_stats(weather_hs)
                elif weather_input == "3" :
                    cities_stats(weather_hs) 
                elif weather_input == "4" :
                    date_stats(weather_hs)
                elif weather_input == "5" :
                    break
                else :
                    print("The Input Not Match")
                    continue
        elif user == "7" :
            temperature_class(weather_hs)
        elif user == "8" :
            hottest_cities(weather_hs)
        else :
            print("The Input Not Match!")
            continue

if __name__ == '__main__' :
    main()