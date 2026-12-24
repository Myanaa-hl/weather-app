import matplotlib.pyplot as plt

def temperature_chart(weather_hs) :
    
    cities = []
    temperatures = []

    for weather in weather_hs :
        cities.append(weather['city'])
        temperatures.append(weather['temperature'])
    
    plt.title("City Temperature")
    plt.xlabel("Cities")
    plt.ylabel("Temperature (°C)")

    plt.show()