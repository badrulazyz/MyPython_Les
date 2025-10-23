
"""
 mini excercise - create variables

Mini Exercise – Data Types & Operations

1) Create variables for:

Your name (string)
Your age (int)
Your height in meters (float)
Your is_student (boolean)

2) Print the type of each variable.

3) Do some math operations using your age and height, for example:

Sum your age + 5
Multiply your height by 2
Show remainder of age ÷ 3

4) Combine your name with a string and print:
"Hello, my name is [name]"

"""

# Exce 1
name = "Badrul"
age = 28
height = 1.7
is_student = False


# Exec 2
print(type(name))
print(type(age))
print(type(height))
print(type(is_student))

# math operation

print(f"My age :{age + 5} years old.")
print(f"My height : {height * 2}M.")
print(f"Remainder age : {age % 3}")
print(f"Hello, my name is {name}")