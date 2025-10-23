"""

** Simple function **

def greet():
    print("Hello Badrul, welcome to IoT learning!")

# Call the function
greet()

Answer : Hello Badrul, welcome to IoT learning!
-----------------------------------------------------

** function parameter **

def greet_user(name):
    print(f"Hello {name}, how are you today?")

greet_user("Badrul")
greet_user("Ali")

def greet_user(name): defines the function
name is a parameter (data you pass in)
You can call it multiple times with different values

Answer :
Hello Badrul, how are you today?                      
Hello Ali, how are you today?                         
                                                      
-------------------------------------------------------

** Function with Return Value **

def add_numbers(a, b):
    result = a + b
    return result  # send result back

total = add_numbers(5, 3)
print(f"The total is {total}")

Answer : The total is 8


"""

# IoT stype Fuction

def check_temperature (temp):
    if temp > 30:
        return "⚠️ Alert: Too hot!"
    elif temp < 20:
        return "❄️ Too cold!"
    else:
        return "✅ Normal temperature."
    
# call back the function

print(check_temperature(18))
print(check_temperature(27))
print(check_temperature(35)) # read last data

