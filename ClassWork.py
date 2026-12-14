# Write a Python program to perform simple calculator operations (Addition, Subtraction, Multiplication and Division) using functions.
def add(a, b):
    print("Addition:", a + b)

def subtract(a, b):
    print("Subtraction:", a - b)

def multiply(a, b):
    print("Multiplication:", a * b)

def divide(a, b):
    if b != 0:
        print("Division:", a / b)
    else:
        print("Cannot divide by zero")


x = int(input("Enter first number: "))
y = int(input("Enter second number: "))

add(x, y)
subtract(x, y)
multiply(x, y)
divide(x, y)

#WAP by using any example demonstrates the use of a function having multiargument & parameters.

# Function with multiple parameters
def student_result(name, m1, m2, m3):
    total = m1 + m2 + m3
    average = total / 3

    print("\nStudent Name:", name)
    print("Total Marks:", total)
    print("Average Marks:", average)


# Main program
name = input("Enter student name: ")
m1 = int(input("Enter marks in Python: "))
m2 = int(input("Enter marks in DBMS: "))
m3 = int(input("Enter marks in DSA: "))

# Function call with multiple arguments
student_result(name, m1, m2, m3)

# Function to calculate AQI
def calculate_aqi(aqi):
    if aqi < 0:
        return -1
    elif aqi <= 50:
        return "Good"
    elif aqi <= 100:
        return "Satisfactory"
    elif aqi <= 200:
        return "Moderate"
    elif aqi <= 300:
        return "Poor"
    elif aqi <= 400:
        return "Very Poor"
    elif aqi <= 500:
        return "Severe"
    else:
        return -1


# Main program
city = input("Enter city name: ")
aqi = int(input("Enter AQI value: "))

result = calculate_aqi(aqi)

print("\nCity Name:", city)

if result == -1:
    print("Invalid AQI value")
else:
    print("Air Quality Index:", aqi)
    print("Air Quality:", result)


# WAP for sum of odd numbers.
n = int(input("Enter the limit: "))
total = 0
for i in range(1, n + 1):
    if i % 2 != 0:
        total += i
print("Sum of odd numbers:", total)


# Program using nested if
marks = int(input("Enter your marks: "))
if marks >= 35:
    print("You are Pass")

    if marks >= 75:
        print("Grade A")
    else:
        print("Grade B")
else:
    print("You are Fail")


# Demonstrate string operations
s = "Hello Python"
# 1. Concatenation
print("Concatenation:", s + " Programming")\
# 2. Repetition
print("Repetition:", s * 2)
# 3. Slicing
print("Slicing:", s[0:5])
# 4. Uppercase
print("Uppercase:", s.upper())
# 5. Replace
print("Replace:", s.replace("Python", "World"))


# WAP to convert Celsius to Fahrenheit and vice versa using functions.
def celsius_to_fahrenheit(c):
    f = (c * 9 / 5) + 32
    return f

def fahrenheit_to_celsius(f):
    c = (f - 32) * 5 / 9
    return c

print("1. Celsius to Fahrenheit")
print("2. Fahrenheit to Celsius")

choice = int(input("Enter your choice: "))

if choice == 1:
    c = float(input("Enter temperature in Celsius: "))
    print("Temperature in Fahrenheit =", celsius_to_fahrenheit(c))

elif choice == 2:
    f = float(input("Enter temperature in Fahrenheit: "))
    print("Temperature in Celsius =", fahrenheit_to_celsius(f))

else:
    print("Invalid choice")


# Program to calculate average mileage using multiple return statements.
def calculate_mileage(distance, fuel):
    if distance == 0 or fuel == 0:
        return -1
    else:
        mileage = distance / fuel
        return mileage
# Main program
distance = float(input("Enter distance travelled in km: "))
fuel = float(input("Enter fuel used in litres: "))

result = calculate_mileage(distance, fuel)

if result == -1:
    print("Invalid input. Distance or fuel cannot be zero.")
else:
    print("Average mileage =", result, "km/litre")


# Write a python code to calculate distance between two points by using distance formula.

import math
x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))

distance = math.sqrt((x2 - x1)**2 + (y2 - y1)**2)
print("Distance between two points =", distance)


# Write a Program to generate the following output 1 2 3 4 5 6 7 8 9
for i in range(9, 0, -1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()


# Function to accept Terms and Conditions
def terms():
    response = input("Do you accept the Terms and Conditions? (yes/no): ")
    return response
# Main program
n = int(input("Enter the number of users: "))

for i in range(n):
    print("\nUser", i + 1)
    result = terms()

    if result.lower() == "yes":
        print("You have accepted the Terms and Conditions.")

    elif result.lower() == "no":
        print("You have rejected the Terms and Conditions.")

    else:
        print("Invalid response. Please enter yes or no.")


# WAP to calculate area of cube, circle, rectangle, cylinder, cone, sphere, parallelogram.
import math

def cube(a):
    return 6 * a * a

def circle(r):
    return math.pi * r * r

def rectangle(l, b):
    return l * b

def cylinder(r, h):
    return 2 * math.pi * r * (r + h)

def cone(r, h):
    slant = math.sqrt(r * r + h * h)
    return math.pi * r * (r + slant)

def sphere(r):
    return 4 * math.pi * r * r

def parallelogram(b, h):
    return b * h

print("1. Cube")
print("2. Circle")
print("3. Rectangle")
print("4. Cylinder")
print("5. Cone")
print("6. Sphere")
print("7. Parallelogram")

choice = int(input("Enter your choice (1-7): "))

if choice == 1:
    a = float(input("Enter side of cube: "))
    print("Surface area of cube =", cube(a))

elif choice == 2:
    r = float(input("Enter radius of circle: "))
    print("Area of circle =", circle(r))

elif choice == 3:
    l = float(input("Enter length: "))
    b = float(input("Enter breadth: "))
    print("Area of rectangle =", rectangle(l, b))

elif choice == 4:
    r = float(input("Enter radius of cylinder: "))
    h = float(input("Enter height: "))
    print("Total surface area of cylinder =", cylinder(r, h))

elif choice == 5:
    r = float(input("Enter radius of cone: "))
    h = float(input("Enter height: "))
    print("Total surface area of cone =", cone(r, h))

elif choice == 6:
    r = float(input("Enter radius of sphere: "))
    print("Surface area of sphere =", sphere(r))

elif choice == 7:
    b = float(input("Enter base: "))
    h = float(input("Enter height: "))
    print("Area of parallelogram =", parallelogram(b, h))

else:
    print("Invalid choice")