temperature = 35
is_raining = False

if temperature > 30:
    print("It's a hot day")

    if is_raining:
        print("Bring an umbrella")
    else:
        print("You don't need an umbrella")

elif temperature >= 20 and temperature < 30:
    print("It's a nice day")

    if is_raining:
        print("Bring an umbrella")
    else:
        print("You don't need an umbrella")

elif temperature < 20:
    print("It's a cold day")

    if is_raining:
        print("Wear a jacket and bring an umbrella")
    else:
        print("Stay warm!")

else:
    print("It's a normal day")
