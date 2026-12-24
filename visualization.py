import matplotlib.pyplot as plt

def temperature_chart(weather_hs) :
    
    cities = []
    temperatures = []

  
    cities_count = {}
    temperature_count = {}
    for weather in weather_hs :
        city = weather['city']
        temperature = weather['temperature']
        
        cities_count[city] = cities_count.get(city, 0) + temperature
        temperature_count[city] = temperature_count.get(city, 0) + 1
        
    for city in cities_count :
        average = cities_count[city] / temperature_count[city]
        
        cities.append(city)
        temperatures.append(average)
    
    plt.figure(figsize=(12, 6))
    plt.xticks(rotation=60, ha='right')
    plt.tight_layout()
    
    plt.barh(cities[:5], temperatures[:5])
    
    plt.title("City Temperature")
    plt.xlabel("Cities")
    plt.ylabel("Temperature (°C)")

    plt.show()