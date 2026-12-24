import matplotlib.pyplot as plt

cities = ["Jakarta", "London", "Tokyo", "Makassar"]
temperatures = [30, 12, 18, 32]

plt.plot(cities, temperatures)

plt.title("City Temperature")
plt.xlabel("Cities")
plt.ylabel("Temperature (°C)")

plt.show()