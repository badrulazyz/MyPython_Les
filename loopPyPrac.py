"""
*** Example basic loop run 5 times ***

count = 1

while count <=5:
    print(f"Loop number {count}")
    count += 1 

answer

Loop number 1
Loop number 2
Loop number 3
Loop number 4
Loop number 5

"""

#** Simulate IoT Sensor Reading

import time

Temperature = 25

while True:
    
    print(f"Current Temperature : {Temperature} Degree Celcius")
    if Temperature > 30:
        print ("⚠️ Alert: Temperature too high!")
        break

    else:
        print("✅ Temperature is normal.")

    Temperature += 1
    time.sleep(2)