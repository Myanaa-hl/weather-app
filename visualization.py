import matplotlib.pyplot as plt

def temperature_chart(weather_hs) :
    
    country_hot = []
    country_moderate = []
    country_cold = []
    
    temperatures_cold = []
    temperatures_hot = []
    temperatures_moderate = []

    #temperature
    cthot_count = {}
    ctcold_count = {}
    ctmod_count = {}
    #amount
    hot_count = {}
    cold_count = {}
    moderate_count = {}
    
    for weather in weather_hs :
        country = weather['country']
        temperature = weather['temperature']
        cthot_count[country] = cthot_count.get(country, 0) + temperature
        ctcold_count[country] = ctcold_count.get(country, 0) + temperature
        ctmod_count[country] = ctmod_count.get(country, 0) + temperature
        
        hot_count[country] = hot_count.get(country, 0) + 1
        cold_count[country] = cold_count.get(country, 0) + 1
        moderate_count[country] = moderate_count.get(country, 0) + 1
        
    #moderate
    for country in ctmod_count :
        average = ctmod_count[country] / moderate_count[country]
        if 10 <= average < 25 :
            temperatures_moderate.append(average)
            country_moderate.append(country)
    
    #cold
    for country in ctcold_count :
        average = ctcold_count[country] / cold_count[country]
        if average < 10 :
            temperatures_cold.append(average)
            country_cold.append(country)
    
    for country in cthot_count :
        average - cthot_count[country] / hot_count[country]
        if average >= 25 : 
            temperatures_hot.append(average)
            country_hot.append(country)
            
        