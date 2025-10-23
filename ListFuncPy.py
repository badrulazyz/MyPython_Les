

"""
eading multiple IoT sensors — like temperature, humidity, and motion — 
using loops and functions.
# IoT Temperature Monitoring Simulation

"""
# 1️⃣ Define function
def check_temperature(temp):
    if temp > 30:
        return "⚠️ Too hot!"
    elif temp < 20:
        return "❄️ Too cold!"
    else:
        return "✅ Normal temperature."

# 2️⃣ List of simulated sensor readings
temperatures = [18, 22, 27, 31, 35, 25]

# 3️⃣ Loop through readings
for t in temperatures:
    status = check_temperature(t)
    print(f"Temperature: {t}°C → {status}")
