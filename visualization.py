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
    
    plt.figure(figsize=(12, max(8, len(cities) * 0.33)))
    plt.tight_layout()
    
    plt.barh(cities[:15], temperatures[:15], height=0.55)
    
    plt.title("City Temperature")
    plt.ylabel("Cities")
    plt.xlabel("Temperature (°C)")

    plt.show()