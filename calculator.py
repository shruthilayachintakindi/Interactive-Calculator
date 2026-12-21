# Addition
def add(a, b):
    return a + b


# Subtraction
def subtract(a, b):
    return a - b


# Multiplication
def multiply(a, b):
    return a * b


# Division
def divide(a, b):
    if b == 0:
        return "Error! Cannot divide by zero."
    return a / b
# Kilometres to Miles
def km_to_miles(km):
    return km * 0.621371


# Celsius to Fahrenheit
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32
def get_number(message):
    while True:
        try:
            number = float(input(message))
            return number
        except ValueError:
            print("Invalid input! Please enter a number.")
while True:

    print("\n==============================")
    print("   INTERACTIVE CALCULATOR")
    print("==============================")

    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Kilometres to Miles")
    print("6. Celsius to Fahrenheit")
    print("7. Quit")

    choice = input("Enter your choice (1-7): ")

    if choice == "1":
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")
        print("Result:", add(a, b))

    elif choice == "2":
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")
        print("Result:", subtract(a, b))

    elif choice == "3":
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")
        print("Result:", multiply(a, b))

    elif choice == "4":
        a = get_number("Enter first number: ")
        b = get_number("Enter second number: ")
        print("Result:", divide(a, b))

    elif choice == "5":
        km = get_number("Enter kilometres: ")
        print("Miles:", km_to_miles(km))

    elif choice == "6":
        celsius = get_number("Enter temperature in Celsius: ")
        print("Fahrenheit:", celsius_to_fahrenheit(celsius))

    elif choice == "7":
        print("Thank you for using the calculator!")
        break

    else:
        print("Invalid choice! Please select between 1 and 7.")
