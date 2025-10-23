
# AnalyzeLog.py

# Step 1: Read all lines from log file
with open ("sensor_log.txt","r", encoding="utf-8") as file:
    data = file.readlines()

print("Log file content: ")
for line in data:
    print(line.strip())


# Step 2: Extract temperature values from the file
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

print("\n🌡️ All recorded temperatures:", temperatures)


# Step 3: Calculate statistics
if len(temperatures) > 0:
    average_temp = sum(temperatures) / len(temperatures)
    print(f"\n📊 Average Temperature: {average_temp:.2f}°C")
    print(f"🔥 Highest Temperature: {max(temperatures)}°C")
    print(f"❄️ Lowest Temperature: {min(temperatures)}°C")
else:
    print("⚠️ No temperature data found.")



# Step 4: Count alert messages
hot_alerts = 0
cold_alerts = 0
normal_readings = 0

with open("sensor_log.txt", "r", encoding="utf-8") as file:
    for line in file:
        if "Too hot" in line:
            hot_alerts += 1
        elif "Too cold" in line:
            cold_alerts += 1
        elif "Normal" in line:
            normal_readings += 1

print("\n📈 Summary Report:")
print(f"⚠️ Hot Alerts: {hot_alerts}")
print(f"❄️ Cold Alerts: {cold_alerts}")
print(f"✅ Normal Readings: {normal_readings}")



