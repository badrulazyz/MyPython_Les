import matplotlib.pyplot as plt

# Read and extract temperature data
temperatures = []

with open("sensor_log.txt", "r", encoding="utf-8") as file:
    for line in file:
        parts = line.split("°C")
        if len(parts) > 1:
            try:
                temp = int(parts[0].split(":")[1])
                temperatures.append(temp)
            except:
                pass

print("🌡️ Loaded Temperatures:", temperatures)

# Generate X-axis (time or reading number)
reading_numbers = list(range(1, len(temperatures) + 1))

# Plot the temperature graph
plt.figure(figsize=(8, 5))
plt.plot(reading_numbers, temperatures, marker='o', linestyle='-', linewidth=2)

# Add labels and title
plt.title("IoT Temperature Readings Over Time")
plt.xlabel("Reading Number")
plt.ylabel("Temperature (°C)")
plt.grid(True)

# Show the graph
plt.show()
