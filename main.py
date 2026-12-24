from stats import weather_stats, ovr_stats, cities_stats, date_stats
from weathers import weather, weather_load, weather_save, history_weather, search_weather, delete_weather, update_weather, comparing
from classification import cold_class, overall_classification, moderate_class, hottest_class, most_search
from visualization import temperature_chart

wide = 40
def main_stats(weather_hs) :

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

def main_classification(weather_hs) :

    print()
    print("=" * wide)
    print(f"{'WEATHER CLASSIFICATION':^{wide}}")
    print("=" * wide)
    
    while True :
        print("1. Weather Classification")
        print("2. Cold Weather")
        print("3. Moderate Weather")
        print("4. Hot Weather")
        print("5. Most Search")
        print("6. Quit")
        print()
        
        weather_input = input("Use Number: ")
                
        if weather_input == "1" :
           overall_classification(weather_hs)
        elif weather_input == "2" :
            cold_class(weather_hs)
        elif weather_input == "3" :
            moderate_class(weather_hs) 
        elif weather_input == "4" :
            hottest_class(weather_hs)
        elif weather_input == "5" :
            most_search(weather_hs)
        elif weather_input == "6" :
            break
        else :
            print("The Input Not Match")
    
                    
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
        print("7. Weather Classification")
        print("8. Compare Cities")
        print("9. Temperatures Chart")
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
            main_stats(weather_hs)
        elif user == "7" :
            main_classification(weather_hs)
        elif user == "8" :
            comparing()
        elif user == "9" :
            temperature_chart(weather_hs)
        else :
            print("The Input Not Match!")
            continue

if __name__ == '__main__' :
    main()