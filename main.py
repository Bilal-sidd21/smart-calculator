from arithmetic import *
from bmi import *
from temperature import *
from length import *

while True:
    print("\n===== SMART CALCULATOR =====")
    print("1. Arithmetic")
    print("2. BMI Calculator")
    print("3. Temperature Converter")
    print("4. Length Converter")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Arithmetic
    if choice == "1":
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))

        print("1. Add\n2. Subtract\n3. Multiply\n4. Divide")
        op = input("Choose operation: ")

        if op == "1":
            print("Result:", add(a, b))
        elif op == "2":
            print("Result:", subtract(a, b))
        elif op == "3":
            print("Result:", multiply(a, b))
        elif op == "4":
            print("Result:", divide(a, b))
        else:
            print("Invalid operation")

    # BMI
    elif choice == "2":
        weight = float(input("Enter weight (kg): "))
        height = float(input("Enter height (m): "))

        bmi = calculate_bmi(weight, height)
        print("BMI:", bmi)
        print("Category:", bmi_category(bmi))

    # Temperature
    elif choice == "3":
        print("1. C to F\n2. F to C")
        t = input("Choose: ")

        if t == "1":
            c = float(input("Enter Celsius: "))
            print("Fahrenheit:", c_to_f(c))
        elif t == "2":
            f = float(input("Enter Fahrenheit: "))
            print("Celsius:", f_to_c(f))
        else:
            print("Invalid choice")

    # Length
    elif choice == "4":
        print("1. m to km\n2. km to m\n3. m to feet\n4. feet to m")
        l = input("Choose: ")

        if l == "1":
            m = float(input("Enter meters: "))
            print("KM:", meters_to_km(m))
        elif l == "2":
            km = float(input("Enter km: "))
            print("Meters:", km_to_meters(km))
        elif l == "3":
            m = float(input("Enter meters: "))
            print("Feet:", meters_to_feet(m))
        elif l == "4":
            f = float(input("Enter feet: "))
            print("Meters:", feet_to_meters(f))
        else:
            print("Invalid choice")

    # Exit
    elif choice == "5":
        print("Goodbye 👋")
        break

    else:
        print("Invalid input, try again!")