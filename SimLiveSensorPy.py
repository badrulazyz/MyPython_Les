"""
Adding Random + Time → Live Sensor Simulation
random.randint(18, 90) → new random value each loop
time.sleep(2) → waits 2 seconds between readings
Stop it anytime with Ctrl + C in VS Code
Save record the log. file

"""

import random
import time

def check_temperature(temp):
    if temp > 30:
        return "⚠️ Too hot!"
    elif temp < 20:
        return "❄️ Too cold!"
    else:
        return "✅ Normal temperature."

print("🌡️ IoT Data Logger Started...")

while True:
    temperature = random.randint(15, 90)
    status = check_temperature(temperature)
    log_entry = f"Temperature: {temperature}°C → {status}\n"

    # ✅ use utf-8 encoding to handle emojis/symbols
    with open("sensor_log.txt", "a", encoding="utf-8") as file:
        file.write(log_entry)

    print(log_entry.strip())
    time.sleep(3)
