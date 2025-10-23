"""
Explanation 1:
range(5) means numbers from 0 → 4
i changes value each time (0, 1, 2, 3, 4)
You can customize the start and end too → range(1, 6) gives 1 → 5

for i in range(5):
    print(f"This is loop numnber {i}")

answer 
This is loop numnber 0
This is loop numnber 1
This is loop numnber 2
This is loop numnber 3
This is loop numnber 4

--------------------------------------------------------------------
Explanation 2: 
range(0, 10, 2) → start from 0, stop before 10, increase by 2
for i in range(0, 10, 2):
    print(f"Value: {i}")

answer
Value: 0
Value: 2
Value: 4
Value: 6
Value: 8

-------------------------------------------------------------------

Explaination 3:
devices = ["Temperature Sensor", "Humidity Sensor", "Motion Sensor"]
for device in devices:
    print(f"Reading data from: {device}")

answer
Reading data from: Temperature Sensor
Reading data from: Humidity Sensor
Reading data from: Motion Sensor
"""



sensor = [25,29,33,31,27] #list of the temperature 

for temp in sensor:
    print(f"Current Temperature : {temp} degree Celcuis")

    if temp > 30: 
        print(f"Current temperature: {temp}°C")
    
    if temp > 30:
        print("⚠️ Alert: Too hot!")
    else:
        print("✅ Normal temperature.")
    print("-----")  # separator line
